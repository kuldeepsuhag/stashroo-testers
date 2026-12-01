#!/usr/bin/env bash
# Fast build for Expo / React Native apps: when only the app's JavaScript changed since the
# last full build (same native key), take that build and swap in a freshly bundled JS, instead
# of compiling the whole app again (iOS: about 29 minutes down to about 3).
# Usage: bash scripts/build/jsswap.sh <android|ios> <app dir> <base app: app.apk | app-ios.tgz>
# Output: $GITHUB_WORKSPACE/app.apk or app-ios.tgz, like android.sh / ios.sh.
# Exits non-zero on any problem: the workflow then does a full build.
# All tool output goes to results/build-<platform>.log (encrypted later).
set -euo pipefail
PLAT=$1; APP=$2; BASE=$3
ROOT=${GITHUB_WORKSPACE:-$PWD}; mkdir -p "$ROOT/results"; LOG="$ROOT/results/build-$PLAT.log"
T=$(mktemp -d); BASE=$(cd "$(dirname "$BASE")" && pwd)/$(basename "$BASE")
q() { "$@" >>"$LOG" 2>&1; }
cd "$APP"
[ -d node_modules ] || { q npm ci || q npm install; }
echo "Fast build: bundling the JavaScript for $PLAT"
q env CI=1 NODE_ENV=production npx expo export:embed --platform "$PLAT" --dev false --minify true \
  --bundle-output "$T/bundle.js" --assets-dest "$T/assets" --reset-cache
[ -s "$T/bundle.js" ] || { echo "::warning::fast build: no bundle"; exit 1; }
# Hermes bytecode, compiled by the same hermesc the full build uses (from the app's own node_modules)
case "$(uname)" in Darwin) H=osx-bin ;; *) H=linux64-bin ;; esac
HC=$(find node_modules/hermes-compiler node_modules/react-native/sdks -path "*$H/hermesc" -type f 2>/dev/null | head -1 || true)
if [ -n "$HC" ]; then chmod +x "$HC"; q "$HC" -emit-binary -max-diagnostic-width=80 -O -out "$T/bundle.hbc" "$T/bundle.js"; mv "$T/bundle.hbc" "$T/bundle.out"
else echo "::warning::fast build: no hermesc, shipping plain JavaScript"; cp "$T/bundle.js" "$T/bundle.out"; fi

case "$PLAT" in
  android)
    BT=$(ls -d "${ANDROID_HOME:-$ANDROID_SDK_ROOT}"/build-tools/* | sort -V | tail -1)
    mkdir -p "$T/apk/assets"; cp "$T/bundle.out" "$T/apk/assets/index.android.bundle"
    cp "$BASE" "$T/in.apk"
    # Same entry as the full build, then a fresh signature (the emulator starts empty each run)
    (cd "$T/apk" && q zip -q "$T/in.apk" assets/index.android.bundle)
    q zip -q -d "$T/in.apk" 'META-INF/*.SF' 'META-INF/*.RSA' 'META-INF/*.MF' || true
    q "$BT/zipalign" -f -p 4 "$T/in.apk" "$T/aligned.apk"
    q keytool -genkeypair -keystore "$T/k.jks" -storepass android -keypass android -alias k \
      -keyalg RSA -keysize 2048 -validity 3650 -dname "CN=Agent testers"
    q "$BT/apksigner" sign --ks "$T/k.jks" --ks-pass pass:android --key-pass pass:android --out "$ROOT/app.apk" "$T/aligned.apk"
    q "$BT/apksigner" verify "$ROOT/app.apk"
    echo "APK ready (fast build: new JavaScript in the last full build)" ;;
  ios)
    mkdir -p "$T/ios"; tar xzf "$BASE" -C "$T/ios"
    A=$(find "$T/ios" -maxdepth 1 -name '*.app' | head -1); [ -n "$A" ] || exit 1
    [ -f "$A/main.jsbundle" ] || { echo "::warning::fast build: no main.jsbundle in the base app"; exit 1; }
    cp "$T/bundle.out" "$A/main.jsbundle"
    tar czf "$ROOT/app-ios.tgz" -C "$T/ios" "$(basename "$A")"
    echo "Simulator app ready (fast build: new JavaScript in the last full build)" ;;
  *) exit 1 ;;
esac
rm -rf "$T"
