#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=..
mkdir -p build/icon src/FlowWisper/Assets

for s in 16 24 32 48 64 256; do sips -z $s $s "$root/site/icon.png" --out "build/icon/$s.png" >/dev/null; done
python3 - build/icon <<'PY'
import struct, sys, os
d = sys.argv[1]; sizes = [16, 24, 32, 48, 64, 256]
pngs = [open(os.path.join(d, f"{s}.png"), "rb").read() for s in sizes]
out = struct.pack("<HHH", 0, 1, len(sizes)); offset = 6 + 16 * len(sizes)
for s, p in zip(sizes, pngs):
    out += struct.pack("<BBBBHHII", s % 256, s % 256, 0, 0, 1, 32, len(p), offset); offset += len(p)
open(os.path.join(d, "..", "..", "src", "FlowWisper", "Assets", "flowwisper.ico"), "wb").write(out + b"".join(pngs))
PY

afconvert -f WAVE -d LEI16@16000 -c 1 "$root/Resources/sample/sample.m4a" build/icon/sample.wav
python3 - build/icon/sample.wav src/FlowWisper/Assets/sample.wav <<'PY'
import struct, sys
d = open(sys.argv[1], "rb").read(); i = 12; pcm = b""
while i < len(d):
    n = int.from_bytes(d[i+4:i+8], "little")
    if d[i:i+4] == b"data": pcm = d[i+8:i+8+n]
    i += 8 + n + (n & 1)
fmt = struct.pack("<HHIIHH", 1, 1, 16000, 32000, 2, 16)
open(sys.argv[2], "wb").write(b"RIFF" + struct.pack("<I", 4 + 8 + len(fmt) + 8 + len(pcm)) + b"WAVE" + b"fmt " + struct.pack("<I", len(fmt)) + fmt + b"data" + struct.pack("<I", len(pcm)) + pcm)
PY

config=Debug; [ "${RELEASE:-}" = 1 ] && config=Release
for rid in win-x64 win-arm64; do
  out="build/FlowWisper-$rid"
  rm -rf "$out"
  scripts/dotnet.sh publish src/FlowWisper -c "$config" -r "$rid" -o "$out" -p:DebugType=embedded -v quiet -nologo 2>&1 | grep -E ' error |warning CS' | sort -u || true
  [ -f "$out/FlowWisper.exe" ] || { echo "build failed for $rid" >&2; exit 1; }
  [ "$(ls "$out" | grep -v '^FlowWisper.exe$' | grep -v '^test$' | grep -v '^FlowWisper Dev.cmd$' || true)" = "" ] || { echo "unexpected files beside FlowWisper.exe in $out: $(ls "$out")" >&2; exit 1; }
  if [ "$config" = Release ]; then
    arch=x64; [ "$rid" = win-arm64 ] && arch=ARM64
    setup="build/FlowWisper-$(cat "$root/VERSION")-Windows-$arch.exe"
    cp "$out/FlowWisper.exe" "$setup"; echo "$setup"
  fi
  if [ "$config" = Debug ]; then
    printf '@echo off\r\nstart "" "%%~dp0FlowWisper.exe" --dev\r\n' > "$out/FlowWisper Dev.cmd"
    mkdir -p "$out/test"
    scripts/dotnet.sh publish spike/LoopbackProbe -c Release -r "$rid" -o "$out/test" -p:DebugType=none -v quiet -nologo >/dev/null
    cp scripts/flowwisperctl.ps1 "$out/test/"
    cp spike/clips/*.wav "$out/test/" 2>/dev/null || echo "no clips: run spike/make-clips.sh" >&2
  fi
  echo "$out/FlowWisper.exe ($(du -h "$out/FlowWisper.exe" | cut -f1))"
done
