#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
VERSION=${1:?usage: scripts/release_notes.sh <version>}
python3 - "$VERSION" <<'PY'
import json, sys
v = sys.argv[1]
with open("site/changelog.json", encoding="utf-8") as f:
    log = json.load(f)
entry = next((r for r in log if r.get("version") == v), None)
if not entry:
    sys.exit(f"no site/changelog.json section for {v}")
print(f"## {entry['title']}\n")
if entry.get("summary"):
    print(entry["summary"] + "\n")
for item in entry.get("items", []):
    print(f"- **{item['title']}** {item.get('text', '')}".rstrip())
print("\n---\n")
print("Changelog: https://flowwisper.app/changelog/")
PY
