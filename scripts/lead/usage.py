"""Totals the token use of one round (the testers' run plus the lead job) and stores it on
the office page's history entry for that run (notes.json, gh-pages).

usage.py <tester usage jsonl> <lead job usage jsonl> <notes.json> <run id>

Each line is {"who": ..., "in", "out", "cache_read", "cache_write", "total_cost_usd"}: numbers
only. The share uses total_cost_usd (Claude's own weighting of every kind of token), which is
the closest public measure of how much of the plan's limit each part used.
"""
import json
import sys

ROLE = {"lead": "lead", "signoff": "lead", "pm": "pm", "design": "designer", "dev": "developer", "probe": None}


def read(path):
    out = []
    try:
        for line in open(path, encoding="utf-8"):
            try:
                d = json.loads(line)
                if isinstance(d, dict):
                    out.append(d)
            except ValueError:
                pass
    except OSError:
        pass
    return out


def main(tester_file, lead_file, notes_path, run):
    testers = {str(d.get("who")): d for d in read(tester_file)}          # one line per tester, even if logged twice
    rows = [("testers", d) for d in testers.values()] + [(ROLE.get(d.get("who")), d) for d in read(lead_file)]
    use = {}
    for role, d in rows:
        if not role:
            continue
        u = use.setdefault(role, {"cost": 0.0, "tokens": 0, "cache_read": 0})
        u["cost"] += float(d.get("total_cost_usd") or 0)
        u["tokens"] += int(d.get("in") or 0) + int(d.get("out") or 0) + int(d.get("cache_write") or 0)
        u["cache_read"] += int(d.get("cache_read") or 0)
    if not use:
        print("no token use found")
        return
    n = json.load(open(notes_path))
    entry = next((h for h in n.get("history", []) if str(h.get("run")) == str(run)), None)
    if entry is None:
        print("no history entry for this run")
        return
    old = entry.get("usage") or {}
    for role, u in use.items():          # a resumed developer adds to the same round
        if role in old and role != "testers":
            for k in u:
                u[k] += old[role].get(k, 0)
        old[role] = {k: round(v, 3) if isinstance(v, float) else v for k, v in u.items()}
    old.pop("other", None)
    entry["usage"] = old
    json.dump(n, open(notes_path, "w"), indent=2)
    total = sum(v["cost"] for v in old.values()) or 1
    print("token use: " + ", ".join(f"{k} {v['cost'] / total:.0%}" for k, v in sorted(old.items(), key=lambda kv: -kv[1]["cost"])))


if __name__ == "__main__":
    main(*sys.argv[1:5])
