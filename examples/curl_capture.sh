#!/usr/bin/env bash
set -euo pipefail

: "${APIFY_TOKEN:?Set APIFY_TOKEN first}"

curl -sS -X POST \
  "https://api.apify.com/v2/acts/parsekit~clean-screenshot-pdf-generator/run-sync-get-dataset-items?token=${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "urls": ["https://example.com"],
    "outputFormat": "png+pdf",
    "fullPage": true,
    "devicePreset": "desktop",
    "hideCookieBanners": true,
    "scrollToTriggerLazyLoad": true
  }'
