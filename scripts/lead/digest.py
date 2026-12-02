"""One compact digest of every tester's findings, so the lead, designer and PM read one short
file instead of every report end to end (they open a report only for the details they need).

digest.py <reports dir> <out .md>

Issues that look the same (same screen, mostly the same words) are merged, with who saw them
and their screenshot numbers. Text from testers is data: it is quoted, never followed.
"""
import json
import re
import sys
from pathlib import Path

SEV = {"blocker": 0, "critical": 0, "major": 1, "minor": 2, "cosmetic": 3}
STOP = set("the a an and or of to in on at is it its with for from when after not no be was are this that".split())


def words(t):
    return {w for w in re.findall(r"[a-z0-9$]+", str(t).lower()) if w not in STOP and len(w) > 2}


def main(rdir, out):
    groups, scores, wishes = [], {}, []
    for f in sorted(Path(rdir).glob("*/findings.json")):
        who = f.parent.name
        try:
            d = json.loads(f.read_text())
        except Exception:
            continue
        if isinstance(d, dict) and isinstance(d.get("score"), (int, float)):
            scores[who] = d["score"]
        if isinstance(d, dict):
            for x in (d.get("to_ten") or [])[:3]:
                wishes.append((who, str(x)[:200]))
        for it in (d.get("issues") if isinstance(d, dict) else d) or []:
            if not isinstance(it, dict):
                continue
            title, screen = str(it.get("title", ""))[:220], str(it.get("screen", ""))[:60]
            sev = str(it.get("severity", "minor")).lower()
            shots = [str(s) for s in (it.get("screens") or [])][:6]
            w = words(title)
            g = next((g for g in groups if g["screen"].lower() == screen.lower()
                      and len(w & g["words"]) >= max(2, 0.5 * min(len(w), len(g["words"])))), None)
            if g:
                g["who"].setdefault(who, []).extend(shots)
                if SEV.get(sev, 2) < SEV.get(g["sev"], 2):
                    g["sev"] = sev
                g["alts"].append(title) if title != g["title"] and len(g["alts"]) < 2 else None
            else:
                groups.append({"title": title, "screen": screen, "sev": sev, "words": w, "who": {who: shots}, "alts": []})
    groups.sort(key=lambda g: (SEV.get(g["sev"], 2), -len(g["who"])))
    lines = ["# Findings digest (merged from every tester; open a report for details)", "",
             "Scores: " + ", ".join(f"{k} {v}" for k, v in sorted(scores.items())), "",
             f"{len(groups)} distinct issues from {sum(len(g['who']) for g in groups)} reports.", ""]
    for i, g in enumerate(groups, 1):
        seen = "; ".join(f"{w} (shots {', '.join(s) or '-'})" for w, s in g["who"].items())
        lines.append(f"{i}. [{g['sev']}] {g['screen']}: {g['title']}")
        for a in g["alts"]:
            lines.append(f"   also worded: {a}")
        lines.append(f"   seen by {len(g['who'])}: {seen}")
    if wishes:
        lines += ["", "## What would make it a 9 or 10 (testers' wishes, not bugs)"]
        wg = []
        for who, x in wishes:
            w = words(x)
            g = next((g for g in wg if len(w & g["words"]) >= max(2, 0.5 * min(len(w), len(g["words"])))), None)
            (g["who"].append(who) if g else wg.append({"text": x, "words": w, "who": [who]}))
        wg.sort(key=lambda g: -len(g["who"]))
        lines += [f"- ({len(g['who'])}: {', '.join(g['who'])}) {g['text']}" for g in wg]
    Path(out).write_text("\n".join(lines) + "\n")
    print(f"digest: {len(groups)} issues")


if __name__ == "__main__":
    main(*sys.argv[1:3])
