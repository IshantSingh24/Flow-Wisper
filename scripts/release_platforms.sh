#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
VERSION=${1:?usage: scripts/release_platforms.sh <version>}
python3 - "$VERSION" <<'PY'
import json, sys
v = sys.argv[1]
with open("site/changelog.json", encoding="utf-8") as f:
    log = json.load(f)
entry = next((r for r in log if r.get("version") == v), None)
if not entry:
    sys.exit(f"no site/changelog.json section for {v}")
ps = []
for item in entry.get("items", []):
    for p in item.get("platforms", []):
        if p in ("mac", "windows", "linux", "android") and p not in ps:
            ps.append(p)
print("\n".join(ps or ["mac"]))
PY
