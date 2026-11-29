#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=..
afconvert -f WAVE -d LEI16@16000 -c 1 "$root/Resources/sample/sample.m4a" app/src/main/assets/sample.wav
mkdir -p build
if [ "${RELEASE:-}" = 1 ]; then
  ks="${FLOWWISPER_KEYSTORE:-$HOME/.flowwisper-android/release.jks}"
  if [ -f "$ks" ]; then
    export FLOWWISPER_KEYSTORE="$ks"
    [ -n "${FLOWWISPER_KEYSTORE_PASSWORD:-}" ] || FLOWWISPER_KEYSTORE_PASSWORD=$(security find-generic-password -s flowwisper-android-release -w)
    export FLOWWISPER_KEYSTORE_PASSWORD
    scripts/gradle.sh :app:assembleRelease
    out="build/FlowWisper-$(tr -d '[:space:]' < "$root/VERSION")-Android.apk"
    cp app/build/outputs/apk/release/app-release.apk "$out"
    scripts/check-release.sh "$out"
    echo "$out ($(du -h "$out" | cut -f1))"
  else
    echo "no release key ($ks): building unsigned; scripts/keystore.sh makes one" >&2
    scripts/gradle.sh :app:assembleRelease
    cp app/build/outputs/apk/release/app-release-unsigned.apk build/FlowWisper-unsigned.apk && echo "build/FlowWisper-unsigned.apk ($(du -h build/FlowWisper-unsigned.apk | cut -f1))"
  fi
else
  scripts/gradle.sh :app:assembleDebug
  cp app/build/outputs/apk/debug/app-debug.apk build/FlowWisper-dev.apk && echo "build/FlowWisper-dev.apk ($(du -h build/FlowWisper-dev.apk | cut -f1))"
fi
