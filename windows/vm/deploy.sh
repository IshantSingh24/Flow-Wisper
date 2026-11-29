#!/bin/bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
"$here/vmctl.sh" ssh 'Get-Process Flow Wisper -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Sleep 1; Remove-Item C:\flowwisper-test\FlowWisper-win-arm64, C:\flowwisper-test\FlowWisper-win-x64 -Recurse -Force -ErrorAction SilentlyContinue; exit 0'
for rid in win-arm64 win-x64; do "$here/vmctl.sh" put "$here/../build/FlowWisper-$rid" C:/flowwisper-test/; done
"$here/vmctl.sh" put "$here/guest.ps1" C:/flowwisper-test/
echo deployed
