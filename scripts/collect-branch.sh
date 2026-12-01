#!/usr/bin/env bash
# Like collect.sh, but reads the encrypted results from the `results` branch
# (saved there by .github/workflows/stashroo-start.yml) instead of the Actions API.
# Usage: bash scripts/collect-branch.sh <run id> [private_key.pem]
set -euo pipefail
RUN=$1
PRIV=${2:-$HOME/.mobile-agent-testers/kuldeepsuhag_stashroo-testers.pem}
OUT=runs/$RUN
git fetch -q origin +results:refs/remotes/origin/results
rm -rf "$OUT/enc"; mkdir -p "$OUT/enc"
git archive origin/results "runs/$RUN" | tar -x -C "$OUT/enc" --strip-components=2
cp "$OUT/enc/jobs.tsv" "$OUT/enc/conclusion.txt" "$OUT/" 2>/dev/null || true
for key in "$OUT"/enc/*/*.key.bin; do
  [ -f "$key" ] || { echo "No results for run $RUN yet"; exit 1; }
  name=$(basename "$key" .key.bin); dir=$(dirname "$key")
  pass=$(openssl pkeyutl -decrypt -inkey "$PRIV" -pkeyopt rsa_padding_mode:oaep -in "$key")
  mkdir -p "$OUT/$name"; tgz="$dir/$name.tgz"
  openssl enc -d -aes-256-cbc -pbkdf2 -in "$dir/$name.tgz.enc" -pass "pass:$pass" -out "$tgz"
  # Built by jobs that ran untrusted code: refuse escaping paths and symlinks, as collect.sh does.
  if tar tzf "$tgz" | grep -E '(^|/)\.\.(/|$)|^/' >/dev/null || tar tvzf "$tgz" | grep -E '^l' >/dev/null; then
    rm -f "$tgz"; echo "refusing $name: unsafe archive"; exit 1
  fi
  tar xzf "$tgz" -C "$OUT/$name"; rm -f "$tgz"
  [ -f "$OUT/$name/results/agent-output.json" ] && python3 scripts/agent_status.py "$OUT/$name/results/agent-output.json" "$OUT/$name/results/agent-errors.txt" "$name" || true
done
python3 scripts/summarize.py "$OUT" > "$OUT/SUMMARY.md" && echo "Summary: $OUT/SUMMARY.md"
