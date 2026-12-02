"""After the UI designer (lead/DESIGN.md): attach each design note to its fix in
lead/out/fix.json (field `design`), so the PM plans with it and the developer builds from it,
and save the design rules to the private Stashroo repo (docs/design-rules.md on main).

Needs STASHROO_TOKEN and SOURCE_REPO to save the rules; without them it only merges.
"""
import base64
import json
import os
import urllib.request
from pathlib import Path

OUT = Path("lead/out")
fix = json.loads((OUT / "fix.json").read_text()) if (OUT / "fix.json").exists() else []
design = json.loads((OUT / "design.json").read_text()) if (OUT / "design.json").exists() else {}
notes = [n for n in design.get("notes", []) if isinstance(n, dict)]

by_key = {str(n.get("key")): n for n in notes if n.get("key")}
by_issue = {n.get("issue"): n for n in notes if isinstance(n.get("issue"), int)}
merged = 0
for item in fix:
    n = by_key.get(str(item.get("key"))) or by_issue.get(item.get("issue"))
    if not n:
        continue
    item["design"] = {k: str(n.get(k, ""))[:2500] for k in ("approach", "screen", "change", "check")}
    merged += 1
(OUT / "fix.json").write_text(json.dumps(fix, indent=2))
print(f"design notes: {merged} of {len(fix)} fixes ({sum(1 for n in notes if n.get('approach') == 'redesign')} redesign)")

rules = (OUT / "design-rules.md").read_text()[:40000] if (OUT / "design-rules.md").exists() else ""
token, repo = os.environ.get("STASHROO_TOKEN"), os.environ.get("SOURCE_REPO")
if rules.strip() and token and repo:
    url = f"https://api.github.com/repos/{repo}/contents/docs/design-rules.md"
    head = {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"}
    sha = None
    try:
        sha = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=head))).get("sha")
    except Exception:
        pass
    body = {"message": "Designer: Stashroo design rules\n\nCo-Authored-By: Claude <noreply@anthropic.com>",
            "content": base64.b64encode(rules.encode()).decode()}
    if sha:
        body["sha"] = sha
    try:
        urllib.request.urlopen(urllib.request.Request(url, method="PUT", data=json.dumps(body).encode(), headers=head))
        print("design rules saved: docs/design-rules.md")
    except Exception as e:
        print(f"::warning::could not save the design rules: {e}")
