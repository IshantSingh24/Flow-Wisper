#!/bin/bash
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
VM="${VM:-$HOME/VMs/flowwisper-ubuntu}"
o=(-q -i "$VM/vm_key" -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o ControlMaster=auto -o ControlPath="$VM/ssh.sock" -o ControlPersist=600)
ssh "${o[@]}" -p 2223 flowwisper@127.0.0.1 'pkill -f "python3 -m flowwisper[.]app" || true; rm -rf ~/flowwisper-linux'
scp "${o[@]}" -P 2223 -r "$here/build/flowwisper-linux" flowwisper@127.0.0.1:
scp "${o[@]}" -P 2223 "$here/scripts/flowwisperctl" "$here/scripts/smoke.sh" "$here/vm/focus_probe.py" "$here/vm/fullscreen_probe.py" "$here/vm/set_scale.py" "$here/vm/long_session.py" "$here/vm/click.py" "$here/vm/focus_test.sh" flowwisper@127.0.0.1:flowwisper-linux/bin/
scp "${o[@]}" -P 2223 -q "$here/native/voiceprint.c" "$here/native/build.sh" flowwisper@127.0.0.1:flowwisper-linux/lib/
ssh "${o[@]}" -p 2223 flowwisper@127.0.0.1 'cd ~/flowwisper-linux/lib && command -v gcc >/dev/null && bash build.sh . && rm -f voiceprint.c build.sh || echo "no gcc in the VM: sudo apt install build-essential"'
echo "pushed to ~/flowwisper-linux"
