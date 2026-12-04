"""Carries out the lead's decisions (lead/out/decisions.json), so the model itself never
touches GitHub:
  - Stashroo (private): one issue per new fix_now / next / real_phone problem, a comment
    on an open issue seen again, the lead's log in docs/TESTING.md and the full decisions
    in docs/testing/lead/. In verify mode, a comment on the fix PR.
  - this repo (public): the brief's "Focus this round" block (tasks only, no findings) and
    the office page's past scores (score and counts only).
Writes lead/out/fix.json (the fix_now issues) for the developer job.
Usage: python3 scripts/lead/apply.py <run id> <mode> [pr number]
Env: STASHROO_TOKEN, SOURCE_REPO (owner/name), GITHUB_REPOSITORY."""
import base64, datetime, json, os, re, subprocess, sys, urllib.error, urllib.request
from pathlib import Path

RUN, MODE = sys.argv[1], sys.argv[2]
PR = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] else ""
APP = os.environ["SOURCE_REPO"]
TOKEN = os.environ["STASHROO_TOKEN"]
HERE = os.environ.get("GITHUB_REPOSITORY", "")
OUT = Path("lead/out")
D = json.loads((OUT / "decisions.json").read_text())
TODAY = datetime.date.today().isoformat()
RUN_URL = f"https://github.com/{HERE}/actions/runs/{RUN}" if HERE else ""
LABELS = {"fix_now": ("lead: fix now", "d73a4a"), "next": ("lead: next", "fbca04"),
          "real_phone": ("lead: check on a real phone", "1d76db"), "needs_kuldeep": ("lead: needs Kuldeep", "8250df"),
          "tester": ("tester finding", "c5def5")}
DECISION_LABELS = [v[0] for k, v in LABELS.items() if k != "tester"]


def api(method, path, body=None):
    req = urllib.request.Request(f"https://api.github.com/repos/{APP}{path}", method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json"})
    try:
        with urllib.request.urlopen(req) as r:
            return json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        # Expected, not problems: a label that already exists, or removing one the issue doesn't have
        if not ((method == "POST" and path == "/labels" and e.code == 422) or (method == "DELETE" and e.code == 404)):
            print(f"::warning::GitHub {method} {path}: {e.code} {e.read()[:200]!r}")
        return None


def clean(s, n=4000):
    """Model output becomes issue text: no mentions or HTML, bounded length."""
    s = re.sub(r"@(?=\w)", "@​", str(s or ""))
    return re.sub(r"<[^>]{0,200}>", "", s)[:n]


# ---- labels and issues ----
for name, color in LABELS.values():
    api("POST", "/labels", {"name": name, "color": color})   # 422 when it exists: fine

open_issues = api("GET", "/issues?state=open&per_page=100&labels=" + urllib.request.quote(LABELS["tester"][0])) or []
by_key = {}
for i in open_issues:
    m = re.search(r"<!-- lead-key:([\w-]+) -->", i.get("body") or "")
    if m:
        by_key[m.group(1)] = i["number"]

fix = []
for f in D.get("findings", []):
    dec, key = f.get("decision"), re.sub(r"[^\w-]", "", f.get("key", ""))[:60]
    if dec not in ("fix_now", "next", "real_phone", "needs_kuldeep") or not key:
        continue
    num = f.get("existing_issue") or by_key.get(key)
    if num:
        api("POST", f"/issues/{num}/comments", {"body": clean(
            f"Seen again in [run {RUN}]({RUN_URL}) ({', '.join(f.get('personas', []))}). "
            f"Lead decision now: **{dec.replace('_', ' ')}**. {f.get('reason', '')}")})
        # one decision label at a time: a backlog issue pulled back in loses "lead: next"
        for old in DECISION_LABELS:
            if old != LABELS[dec][0]:
                api("DELETE", f"/issues/{num}/labels/{urllib.request.quote(old)}")
        api("POST", f"/issues/{num}/labels", {"labels": [LABELS[dec][0]]})
    else:
        body = clean(
            f"**What happens:** {f.get('detail', '')}\n\n**Screen:** {f.get('screen', '')} · **Severity:** {f.get('severity', '')}"
            f" · **Testers:** {', '.join(f.get('personas', []))}\n\n**Lead decision:** {dec.replace('_', ' ')} "
            f"({f.get('priority', '')}). {f.get('reason', '')}\n\n**Fixed when:** {f.get('acceptance', '')}\n\n"
            f"Found in [tester run {RUN}]({RUN_URL}). Reports are encrypted; decrypt with scripts/collect-branch.sh.\n\n"
            f"<!-- lead-key:{key} -->")
        r = api("POST", "/issues", {"title": clean(f.get("title", key), 200), "body": body,
                                   "labels": [LABELS["tester"][0], LABELS[dec][0]]})
        num = r and r.get("number")
    if dec == "fix_now" and num:
        fix.append({"issue": num, "key": key, **{k: f.get(k) for k in ("title", "screen", "detail", "acceptance", "personas", "priority", "severity")}})
# No cap: the project manager splits these into work packages for the developer
seen = set(); fix = [x for x in fix if not (x["issue"] in seen or seen.add(x["issue"]))]
(OUT / "fix.json").write_text(json.dumps(fix, indent=2))
print(f"fix_now issues: {[x['issue'] for x in fix]}")

# ---- verify mode: report on the fix PR ----
if MODE == "verify" and PR:
    rows = "\n".join(f"| #{v.get('issue')} | {v.get('result', '').replace('_', ' ')} | {clean(v.get('note', ''), 300)} |"
                     for v in D.get("verify", []))
    blockers = [f for f in D.get("findings", []) if f.get("decision") == "fix_now"]
    verdict = "Ready to merge: every fix held and nothing new blocks it." if rows and not blockers and all(
        v.get("result") == "fixed" for v in D.get("verify", [])) else "Not ready yet: see below."
    api("POST", f"/issues/{PR}/comments", {"body": clean(
        f"**Lead check of the rerun ([run {RUN}]({RUN_URL})):** {verdict}\n\n| Issue | Result | Evidence |\n|---|---|---|\n{rows}\n\n"
        + ("**New problems that block the merge:**\n" + "\n".join(f"- {b.get('title')}: {b.get('reason')}" for b in blockers) if blockers else ""), 60000)})


# ---- docs in Stashroo (docs only, straight to main) ----
def put_file(path, text, message):
    cur = api("GET", f"/contents/{path}")
    body = {"message": message, "content": base64.b64encode(text.encode()).decode()}
    if cur and cur.get("sha"):
        body["sha"] = cur["sha"]
    return api("PUT", f"/contents/{path}", body)


def get_file(path):
    cur = api("GET", f"/contents/{path}")
    return base64.b64decode(cur["content"]).decode() if cur and cur.get("content") else ""


msg = f"Lead review of tester run {RUN}\n\nCo-Authored-By: Claude <noreply@anthropic.com>"
put_file(f"docs/testing/lead/{TODAY}-run-{RUN}.json", json.dumps(D, indent=2), msg)
log = clean((OUT / "log.md").read_text() if (OUT / "log.md").exists() else "", 20000).strip()
testing = get_file("docs/TESTING.md")
if log and testing:
    # a review that ran again (after a pause or a re-run) replaces its old section, never doubles it
    testing = re.sub(rf"### [^\n]*· run {re.escape(RUN)} · lead review\n.*?(?=\n### |\n## |\Z)", "", testing, flags=re.S)
    testing = re.sub(r"\n{3,}", "\n\n", testing)
    head = "## Lead decisions\n\nWritten by the lead agent after each tester run (newest first). Full decisions: docs/testing/lead/.\n"
    if "## Lead decisions" in testing:
        testing = testing.replace(head, head + "\n" + log + "\n", 1) if head in testing else testing.replace("## Lead decisions\n", "## Lead decisions\n\n" + log + "\n", 1)
    else:
        anchor = "## Still to test on real phones"
        testing = testing.replace(anchor, head + "\n" + log + "\n\n" + anchor, 1) if anchor in testing else testing + "\n" + head + "\n" + log + "\n"
    put_file("docs/TESTING.md", testing, msg)

# ---- this repo: next run's focus (tasks only) ----
focus = [re.sub(r"[`<>]", "", str(t))[:200] for t in D.get("focus", [])][:6]
brief = Path("briefs/stashroo.md")
if focus and brief.exists():
    t = brief.read_text()
    block = "<!-- lead:focus -->\nFocus this round (set by the lead): spend extra actions on these, as your persona:\n" + \
            "\n".join(f"- {x}" for x in focus) + "\n<!-- /lead:focus -->"
    t = re.sub(r"<!-- lead:focus -->.*?<!-- /lead:focus -->", block, t, flags=re.S) if "<!-- lead:focus -->" in t else t.replace("Also look at:", block + "\n\nAlso look at:", 1)
    brief.write_text(t)
nxt = D.get("personas_next") or {}
(OUT / "personas_next.json").write_text(json.dumps({"android": [p for p in nxt.get("android", []) if re.fullmatch(r"[a-z]+", str(p))][:2],
                                                    "ios": [p for p in nxt.get("ios", []) if re.fullmatch(r"[a-z]+", str(p))][:2]}))
# score and counts for the office page (no findings: it's public)
counts = {d: sum(1 for f in D.get("findings", []) if f.get("decision") == d) for d in ("fix_now", "next", "real_phone", "wont_fix", "needs_kuldeep")}
V = D.get("verify") or []
fixes = {r: sum(1 for v in V if v.get("result") == r) for r in ("fixed", "not_fixed", "regressed")}
blockers = sum(1 for f in D.get("findings", []) if f.get("severity") == "blocker")
# blockers the PR itself caused (hold the merge); a blocker that was already in main does not
pr_blockers = sum(1 for f in D.get("findings", []) if f.get("severity") == "blocker" and f.get("from_pr"))
sc = D.get("scores") or {}
panel = [sc[k] for k in ("grace", "noah") if isinstance(sc.get(k), (int, float))]
# typical users: everyone except the most extreme text sizes (200% on Android, the iOS accessibility sizes)
def _extreme(pid):
    try:
        d = next(p for p in json.loads(Path("personas.json").read_text()) if p["id"] == pid)["device"]
    except Exception:
        return False
    return (d.get("font_scale") or 1) >= 2 or str(d.get("text_size", "")).startswith("accessibility")
typical = [v for k, v in sc.items() if isinstance(v, (int, float)) and not _extreme(k)]
(OUT / "office.json").write_text(json.dumps({"score": D.get("score"), "panel": round(sum(panel) / len(panel), 1) if panel else None,
                                             "typical": round(sum(typical) / len(typical), 1) if typical else None,
                                             "reports": D.get("reports"), "mode": MODE, "counts": counts, "fixes": fixes,
                                             "blockers": blockers, "pr_blockers": pr_blockers, "run": RUN}))
print("applied", counts)
