"""Carries out the project manager's plan (lead/out/plan.json, after the lead signed it off):
  - lead/out/batches.json: the developer's work packages, in order. Every fix_now issue is in
    one package; any the plan missed go in a last package, so nothing is dropped.
  - lead/out/personas_next.json: the testers for the next run (only real persona ids).
  - briefs/stashroo.md: the test scenarios and who runs which, between pm:plan markers.
    The brief is public, so only scenario text goes there (tasks and expected results).
  - Stashroo (private): the lead and PM discussion in docs/testing/lead/.
Usage: python3 scripts/lead/plan.py <run id>   Env: STASHROO_TOKEN, SOURCE_REPO."""
import base64, datetime, json, os, re, sys, urllib.request
from pathlib import Path

RUN = sys.argv[1]
OUT = Path("lead/out")
fix = json.loads((OUT / "fix.json").read_text()) if (OUT / "fix.json").exists() else []
try:
    plan = json.loads((OUT / "plan.json").read_text())
except Exception as e:  # no plan: one package per 6 fixes, keep the lead's own suggestion
    print(f"::warning::no usable plan.json ({e}); using the lead's order")
    plan = {}

# ---- work packages ----
by_issue = {x["issue"]: x for x in fix}
by_key = {x.get("key"): x for x in fix}
used, batches = set(), []
for pkg in plan.get("packages", []):
    items = []
    for ref in pkg.get("issues", []):
        r = str(ref).lstrip("#")
        x = by_issue.get(int(r)) if r.isdigit() else by_key.get(r)
        if x and x["issue"] not in used:
            used.add(x["issue"]); items.append(x)
    for i in range(0, len(items), 6):
        batches.append({"name": str(pkg.get("name", "Package"))[:80], "why": str(pkg.get("why", ""))[:300], "items": items[i:i + 6]})
rest = [x for x in fix if x["issue"] not in used]
for i in range(0, len(rest), 6):
    batches.append({"name": "Remaining fixes", "why": "not placed in a package by the plan", "items": rest[i:i + 6]})
(OUT / "batches.json").write_text(json.dumps(batches, indent=2))
print(f"{len(batches)} work package(s), {sum(len(b['items']) for b in batches)} fixes")

# ---- testers for the next run ----
personas = json.loads(Path("personas.json").read_text())
if isinstance(personas, dict) and "personas" in personas:
    personas = personas["personas"]
plat = {p["id"]: p.get("platform") for p in personas} if isinstance(personas, list) else {k: v.get("platform") for k, v in personas.items()}
# Stashroo is for English-speaking countries: only testers with an English phone (en-*).
# grace and noah are the fixed panel; the second tester per platform is the PM's pick.
english = {p["id"] for p in personas if str(p.get("locale", "")).startswith("en-")} if isinstance(personas, list) else set()
pn = plan.get("personas_next") or {}
nxt = {}
for pf, anchor, spare in (("android", "grace", "liam"), ("ios", "noah", "olivia")):
    picks = [p for p in pn.get(pf, []) if plat.get(p) == pf and p in english]
    for extra in (anchor, spare):
        if len(picks) < 2 and extra not in picks and extra in english:
            picks.append(extra)
    nxt[pf] = picks[:2]   # Pro plan: 2 + 2 per round
if nxt["android"] or nxt["ios"]:
    (OUT / "personas_next.json").write_text(json.dumps(nxt))
print("next testers:", nxt)

# ---- scenarios in the (public) brief ----
safe = lambda s, n: re.sub(r"[`<>]", "", str(s or ""))[:n]
sc = [s for s in plan.get("scenarios", []) if isinstance(s, dict) and s.get("id")][:45]
if sc:
    ids = {s["id"] for s in sc}
    lines = ["<!-- pm:plan -->", "Test plan for this round (set by the project manager and the lead).",
             "Run the scenarios listed for you below, in order, before anything else. For each one, do",
             "the steps as your persona and check the result; anything different goes in your report",
             "with the scenario id. Then, with the actions left, explore freely.", ""]
    for s in sc:
        lines.append(f"- **{safe(s['id'], 8)} · {safe(s.get('title'), 90)}**: {safe(s.get('steps'), 400)} "
                     f"Expect: {safe(s.get('expect'), 300)}")
    lines.append("")
    lines.append("Who runs what (find your name):")
    for who, got in (plan.get("assign") or {}).items():
        if who in plat:
            lines.append(f"- {who}: {', '.join(safe(i, 8) for i in got if i in ids)}")
    lines.append("- anyone not listed: S1 to S10.")
    lines.append("<!-- /pm:plan -->")
    block = "\n".join(lines)
    brief = Path("briefs/stashroo.md"); t = brief.read_text()
    t = re.sub(r"<!-- pm:plan -->.*?<!-- /pm:plan -->", lambda m: block, t, flags=re.S) if "<!-- pm:plan -->" in t \
        else t.replace("Also look at:", block + "\n\nAlso look at:", 1)
    # A retest round (a short plan) gets a smaller budget, so the round ends sooner and uses less of the plan
    budget = "about 70 actions: load the ready-made setup (unless a scenario of yours is about setup), run your scenarios, then stop" if len(sc) <= 15 else "about 120 actions, not 30, so you can run every scenario for you and the seven steps"
    t = re.sub(r"Budget for this app: about \d+ actions[^\n]*", f"Budget for this app: {budget}.", t)
    brief.write_text(t)
    print(f"{len(sc)} scenarios written to the brief")

# ---- the discussion, kept in the private repo ----
disc = (OUT / "discussion.md").read_text()[:60000] if (OUT / "discussion.md").exists() else ""
try:   # the UI designer's summary goes first, so the discussion shows who said what
    dsum = json.loads((OUT / "design.json").read_text()).get("summary", "")
except Exception:
    dsum = ""
if disc and dsum:
    disc = f"**Designer:** {str(dsum)[:1500]}\n\n{disc}"
token, repo = os.environ.get("STASHROO_TOKEN"), os.environ.get("SOURCE_REPO")
if disc and token and repo:
    path = f"docs/testing/lead/{datetime.date.today().isoformat()}-run-{RUN}-discussion.md"
    body = {"message": f"Lead and project manager: plan for run {RUN}\n\nCo-Authored-By: Claude <noreply@anthropic.com>",
            "content": base64.b64encode(f"# Lead and project manager, run {RUN}\n\n{disc}\n".encode()).decode()}
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}/contents/{path}", method="PUT", data=json.dumps(body).encode(),
                                 headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
    try:
        urllib.request.urlopen(req); print("discussion saved:", path)
    except Exception as e:
        print(f"::warning::could not save the discussion: {e}")
