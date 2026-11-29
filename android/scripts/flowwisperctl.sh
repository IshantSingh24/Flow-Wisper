#!/bin/bash
set -euo pipefail
adb="$HOME/.flowwisper-android/sdk/platform-tools/adb"
pkg=com.flowwisper.app.dev
case "${1:-state}" in
  push)
    "$adb" push "$2" /data/local/tmp/flowwisper-push >/dev/null
    "$adb" shell "run-as $pkg sh -c 'cat /data/local/tmp/flowwisper-push > files/$(basename "$2")'; rm /data/local/tmp/flowwisper-push"
    echo "files/$(basename "$2")"; exit 0 ;;
  key)
    f="${FLOWWISPER_KEY_FILE:-$HOME/Library/Application Support/FlowWisper Dev/ling-api-key}"
    [ -f "$f" ] || f="$HOME/Library/Application Support/FlowWisper/ling-api-key"
    "$adb" shell "run-as $pkg sh -c 'mkdir -p files && cat > files/ling-api-key && chmod 600 files/ling-api-key'" < "$f"
    set -- key reload ;;
  aikey)
    f="${FLOWWISPER_KEY_FILE:-$HOME/Library/Application Support/FlowWisper Dev/$2}"
    "$adb" shell "run-as $pkg sh -c 'cat > files/key-import'" < "$f"
    set -- key import key-import ;;
  log) exec "$adb" shell "run-as $pkg cat cache/flowwisper-dev-debug.log" ;;
esac
send() { "$adb" shell am broadcast -a com.flowwisper.app.dev.DEBUG -p "$pkg" -f 0x20 --es cmd "'$*'" 2>&1; }
out=$(send "$@"); printf "%s" "$out" | grep -q "data=" || { sleep 2; out=$(send "$@"); }
data=$(printf '%s' "$out" | sed -n 's/.*data="\(.*\)"$/\1/p' | tr -d '\r')
[ -n "$data" ] && echo "$data" || { echo "$out" >&2; exit 1; }
