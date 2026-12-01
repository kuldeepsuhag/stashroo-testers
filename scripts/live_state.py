#!/usr/bin/env python3
"""Live state for the office page (gh-pages).

Every few seconds, gathers what the page shows into one small file and force-pushes it as the
only commit on the public `live-state` branch: state.json. The page reads that file from
raw.githubusercontent.com, which has no 60-an-hour limit like the API, so it can update every
few seconds instead of every few minutes.

  live_state.py <tester run id>          keep publishing (run it in the background)
  live_state.py <tester run id> --once   publish once, now (the final state when a job ends)

It contains only what the page already shows publicly: the run config, job and step names and
states, and the testers' one-line progress posts from the `live` branch. Never fails the job.
Needs GH_TOKEN (contents: write) and GITHUB_REPOSITORY. Stops on its own after 4 hours.
"""
import json, os, re, subprocess, sys, tempfile, time

REPO = os.environ.get("GITHUB_REPOSITORY", "")
TOKEN = os.environ.get("GH_TOKEN", "")
EVERY, HEARTBEAT, MAX_SECONDS = 8, 60, 4 * 3600


def sh(*a, cwd=None):
    return subprocess.run(a, cwd=cwd, capture_output=True, text=True, timeout=60)


def gh_json(path):
    r = sh("gh", "api", path)
    return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None


def env_file(work):
    r = sh("git", "show", "FETCH_HEAD:stashroo-run.env", cwd=work)
    out = {}
    for line in r.stdout.splitlines():
        m = re.match(r"^(RUN_NOTE|REF|MODEL|ANDROID_PERSONAS|IOS_PERSONAS|LEAD_MODE)=(.*)$", line)
        if m:
            out[m[1]] = m[2].strip().strip('"')
    return out


def lines(work):
    out = {}
    names = sh("git", "ls-tree", "--name-only", "FETCH_HEAD", "live/", cwd=work).stdout.split()
    for n in names:
        m = re.match(r"^(\w+)\|(\d+)\|(.*)$", sh("git", "show", f"FETCH_HEAD:{n}", cwd=work).stdout.strip(), re.S)
        if m:
            out[m[1]] = {"ts": int(m[2]), "line": m[3].strip()[:90]}
    return out


def main():
    if not (REPO and TOKEN) or len(sys.argv) < 2:
        return
    run_id = sys.argv[1]
    once = "--once" in sys.argv
    work = tempfile.mkdtemp(prefix="live-state-")
    url = f"https://x-access-token:{TOKEN}@github.com/{REPO}.git"
    sh("git", "init", "-q", work)
    for k, v in (("user.name", "github-actions[bot]"), ("user.email", "41898282+github-actions[bot]@users.noreply.github.com")):
        sh("git", "config", k, v, cwd=work)
    start, last, last_push, env = time.time(), None, 0, {}
    while time.time() - start < MAX_SECONDS:
        try:
            sh("git", "fetch", "-q", "--depth=1", url, "main", cwd=work)
            env = env_file(work) or env
            sh("git", "fetch", "-q", "--depth=1", url, "live", cwd=work)
            ls = lines(work)
            run = gh_json(f"repos/{REPO}/actions/runs/{run_id}") or {}
            jobs = (gh_json(f"repos/{REPO}/actions/runs/{run_id}/jobs?per_page=60") or {}).get("jobs", [])
            state = {
                "env": env,
                "run": {"id": int(run_id), "status": run.get("status"), "conclusion": run.get("conclusion")},
                "jobs": [{"name": j["name"], "status": j["status"], "conclusion": j["conclusion"],
                          "started": j["started_at"], "done": j["completed_at"],
                          "step": next((s["name"] for s in j.get("steps", []) if s["status"] == "in_progress"), "")}
                         for j in jobs],
                "lines": ls,
            }
            now = time.time()
            if once or state != last or now - last_push >= HEARTBEAT:
                state["ts"] = int(now)
                with open(os.path.join(work, "state.json"), "w") as f:
                    json.dump(state, f, separators=(",", ":"))
                sh("git", "checkout", "-q", "--orphan", "s", cwd=work)
                sh("git", "rm", "-rqf", "--cached", ".", cwd=work)
                sh("git", "add", "state.json", cwd=work)
                sh("git", "commit", "-qm", f"Live state ({run_id})", cwd=work)
                if sh("git", "push", "-q", "--force", url, "HEAD:refs/heads/live-state", cwd=work).returncode == 0:
                    last, last_push = {k: v for k, v in state.items() if k != "ts"}, now
                sh("git", "checkout", "-q", "--detach", cwd=work)
                sh("git", "branch", "-qD", "s", cwd=work)
        except Exception as e:  # never fail the job over the live page
            print(f"live_state: {type(e).__name__}", file=sys.stderr)
        if once:
            return
        time.sleep(EVERY)


if __name__ == "__main__":
    main()
