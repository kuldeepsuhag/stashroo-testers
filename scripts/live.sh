#!/usr/bin/env bash
# Live progress for the office page (gh-pages). A tester writes one line to
# results/<persona>/now.txt as it moves through the app: "<area> | <what it is doing>".
# This posts that line, and nothing else, to the public `live` branch: the commit message is
# "<persona>|<unix time>|<line>". The line is cut to 90 printable characters.
#
#   live.sh say "<line>"   post one line now
#   live.sh watch          post now.txt whenever it changes (run in the background)
#
# Needs LIVE_TOKEN (the job's GITHUB_TOKEN with contents: write) and PERSONA. Never fails the job.
set -u
[ -n "${LIVE_TOKEN:-}" ] && [ -n "${PERSONA:-}" ] || exit 0
REPO="${GITHUB_REPOSITORY:-}"
API="https://api.github.com/repos/$REPO/contents/live/$PERSONA.txt"

clean() { printf '%s' "$1" | tr -cd '[:print:]' | tr '|' '/' | cut -c1-90; }

say() {
  local line msg body sha
  line=$(clean "$1"); [ -n "$line" ] || return 0
  msg="$PERSONA|$(date +%s)|$line"
  for _ in 1 2 3 4; do
    sha=$(curl -fsS -H "Authorization: Bearer $LIVE_TOKEN" "$API?ref=live" 2>/dev/null | python3 -c 'import json,sys; print(json.load(sys.stdin).get("sha",""))' 2>/dev/null)
    body=$(MSG="$msg" SHA="$sha" python3 -c 'import base64,json,os; d={"message":os.environ["MSG"],"branch":"live","content":base64.b64encode(os.environ["MSG"].encode()).decode()}; s=os.environ["SHA"]; d.update({"sha":s} if s else {}); print(json.dumps(d))')
    curl -fsS -o /dev/null -X PUT -H "Authorization: Bearer $LIVE_TOKEN" -H "Content-Type: application/json" -d "$body" "$API" && return 0
    sleep $((RANDOM % 4 + 2))   # another tester pushed at the same moment: try again
  done
  return 0
}

case "${1:-}" in
  say) say "${2:-}" ;;
  watch)
    f="results/$PERSONA/now.txt"; last=""
    while sleep 15; do
      [ -f "$f" ] || continue
      cur=$(tail -n 1 "$f")
      [ "$cur" != "$last" ] || continue
      last=$cur; say "$cur"
    done ;;
esac
exit 0
