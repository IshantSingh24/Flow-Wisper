#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

python3 scripts/site.py
if grep -q '"database_id": "00000000-0000-0000-0000-000000000000"' server/wrangler.jsonc; then
  echo "server/wrangler.jsonc has no database_id yet: run scripts/share-setup.sh first." >&2
  exit 1
fi
(cd server && wrangler d1 migrations apply flowwisper-share --remote && wrangler deploy)
curl -fsS -o /dev/null "https://flowwisper.app/?deployed=$(date +%s)" && echo "Live: https://flowwisper.app/"
curl -fsS "https://flowwisper.app/api/v1/config" && echo
