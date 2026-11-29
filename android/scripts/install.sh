#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
adb="$HOME/.flowwisper-android/sdk/platform-tools/adb"; pkg=com.flowwisper.app.dev
"$adb" install -r build/FlowWisper-dev.apk >/dev/null
"$adb" shell pm grant $pkg android.permission.RECORD_AUDIO
[ "$("$adb" shell getprop ro.build.version.sdk | tr -d "\r")" -ge 33 ] && "$adb" shell pm grant $pkg android.permission.POST_NOTIFICATIONS
"$adb" shell appops set $pkg SYSTEM_ALERT_WINDOW allow
"$adb" shell am start -n $pkg/com.flowwisper.app.MainActivity >/dev/null
echo "installed $pkg"
