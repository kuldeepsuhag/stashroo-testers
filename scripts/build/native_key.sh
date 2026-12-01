#!/usr/bin/env bash
# Prints a key for everything that goes into the native part of a build: when it is the same
# as the last full build's, only JavaScript changed and scripts/build/jsswap.sh can be used.
# It covers every file in the app except JS/TS source, tests and docs (so package.json, the
# lockfile, app.json, app.config.*, config plugins, patches, images, fonts and native folders
# all count), plus this repo's build scripts and the build arguments.
# Usage: bash scripts/build/native_key.sh <app dir> <platform>
set -euo pipefail
ROOT=${GITHUB_WORKSPACE:-$PWD}; APP=$1; PLAT=$2
{
  cd "$APP"
  git ls-files | grep -vE '(^|/)(docs|__tests__|testing|supabase)/|\.(test|spec)\.[jt]sx?$|\.(md|mdx)$' \
    | grep -vE '\.(ts|tsx|js|jsx|mjs|cjs)$' | sort | tr '\n' '\0' | xargs -0 sha256sum
  # JS that runs at build time, not in the bundle
  git ls-files | grep -E '^(app\.config\.[jt]s|plugins/.*|app-intents/.*)$' | sort | tr '\n' '\0' | xargs -0 -r sha256sum
  cd "$ROOT"
  sha256sum scripts/build/*.sh
  printf '%s|%s|%s\n' "$PLAT" "${BUILD_ARGS:-}" "$(printf '%s' "${BUILD_ARGS_SECRET:-}" | sha256sum)"
} | sha256sum | cut -c1-32
