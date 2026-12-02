"""Capture clean full-page PNG + PDF locally using ParseKit Clean Website Screenshot & PDF API."""

import os
from pathlib import Path
from apify_client import ApifyClient

token = os.environ.get("APIFY_TOKEN")
if not token:
    raise SystemExit("Set APIFY_TOKEN first: export APIFY_TOKEN='apify_api_...'")

client = ApifyClient(token)

run = client.actor("parsekit/clean-screenshot-pdf-generator").call(
    run_input={
        "urls": ["https://example.com"],
        "outputFormat": "png+pdf",
        "fullPage": True,
        "devicePreset": "desktop",
        "colorScheme": "light",
        "hideCookieBanners": True,
        "hideChatWidgets": True,
        "scrollToTriggerLazyLoad": True,
    }
)

kvs = client.key_value_store(run["defaultKeyValueStoreId"])
out_dir = Path("downloads")
out_dir.mkdir(exist_ok=True)

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(f"Captured {item['url']} ({item['imageWidth']}x{item['imageHeight']}, {item['renderTimeMs']}ms)")
    if item.get("screenshotKey"):
        rec = kvs.get_record(item["screenshotKey"])
        if rec and rec.get("value"):
            dest = out_dir / item["screenshotKey"]
            dest.write_bytes(rec["value"])
            print(f"  Saved screenshot -> {dest}")
    if item.get("pdfKey"):
        rec = kvs.get_record(item["pdfKey"])
        if rec and rec.get("value"):
            dest = out_dir / item["pdfKey"]
            dest.write_bytes(rec["value"])
            print(f"  Saved PDF        -> {dest}")
