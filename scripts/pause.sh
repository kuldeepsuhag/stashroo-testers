#!/usr/bin/env bash
# Pauses the test loop when Claude's plan usage limit is reached, so nothing runs on half-done
# results. Writes paused.env on main (what to start again) and posts one line on the office
# page. resume.yml checks every 30 minutes and starts it again once the limit has reset.
#
#   pause.sh testers                       start stashroo-start.yml again (same stashroo-run.env)
#   pause.sh lead <run id> <mode> <pr>     start lead.yml again for that tester run
#
# Needs GH_TOKEN (contents: write) and GITHUB_REPOSITORY.
set -eu
WHAT="$1"; RUN="${2:-}"; MODE="${3:-review}"; PR="${4:-}"
case "$WHAT" in testers|lead) ;; *) echo "pause.sh: unknown '$WHAT'"; exit 1 ;; esac
case "$RUN$PR" in *[!0-9]*) echo "pause.sh: run and PR must be numbers"; exit 1 ;; esac
case "$MODE" in review|verify) ;; *) MODE=review ;; esac
D=$(mktemp -d)
git clone -q --depth 1 --branch main "https://x-access-token:${GH_TOKEN}@github.com/${GITHUB_REPOSITORY}.git" "$D"
cat > "$D/paused.env" <<EOF
# Written by scripts/pause.sh: the loop stopped on a Claude usage limit.
# resume.yml starts it again after the reset. Delete this file to cancel the resume.
WHAT=$WHAT
RUN=$RUN
MODE=$MODE
PR=$PR
SINCE=$(date -u +%Y-%m-%dT%H:%M:%SZ)
EOF
cd "$D"
git config user.name "github-actions[bot]"; git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git add paused.env && git commit -qm "Paused on a Claude usage limit ($WHAT)" && { git push -q origin HEAD:main || { git pull -q --rebase origin main && git push -q origin HEAD:main; }; }
cd - >/dev/null; rm -rf "$D"
LIVE_TOKEN="$GH_TOKEN" PERSONA=lead bash scripts/live.sh say "report | Paused: Claude usage limit. Starts again by itself after the reset" || true
echo "::warning title=Paused::Claude usage limit reached. resume.yml starts the $WHAT again after the reset (checks every 30 minutes)."
