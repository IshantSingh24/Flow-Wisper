#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
ENV=~/.flowwisper-signing/ios-appstore.env
[[ -f $ENV ]] || { echo "no $ENV: ios/tools/provision.py appstore > $ENV"; exit 1; }
# shellcheck disable=SC1090
source "$ENV"
RELEASE=1 DEVICE=1 ios/scripts/build.sh
OUT=ios/build/testflight
rm -rf "$OUT" && mkdir -p "$OUT/Payload"
cp -R ios/build/device/FlowWisper.app "$OUT/Payload/"
(cd "$OUT" && zip -qry FlowWisper.ipa Payload)
echo "Packed $OUT/FlowWisper.ipa"
[[ "${1:-}" == --no-upload ]] && exit 0
: "${ASC_KEY_ID:?}" "${ASC_ISSUER_ID:?}"
API_PRIVATE_KEYS_DIR=~/.flowwisper-signing xcrun altool --validate-app -f "$OUT/FlowWisper.ipa" -t ios \
  --apiKey "$ASC_KEY_ID" --apiIssuer "$ASC_ISSUER_ID"
API_PRIVATE_KEYS_DIR=~/.flowwisper-signing xcrun altool --upload-app -f "$OUT/FlowWisper.ipa" -t ios \
  --apiKey "$ASC_KEY_ID" --apiIssuer "$ASC_ISSUER_ID"
