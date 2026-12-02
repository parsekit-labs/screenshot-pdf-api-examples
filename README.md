# Clean Website Screenshot & PDF API Examples (Python, Node.js, cURL & MCP)

Runnable client examples for the **[ParseKit Clean Website Screenshot & PDF API](https://apify.com/parsekit/clean-screenshot-pdf-generator)** on Apify — capture crisp full-page or element screenshots (**PNG / JPEG / WebP**) and print-ready **PDFs** simultaneously in one render pass, with **3-layer Cookie/GDPR banner removal**, **floating chat widget hiding**, **lazy-load image scrolling**, **Dark Mode**, **device presets**, and **same-origin scoped auth headers**.

[![Run on Apify](https://img.shields.io/badge/Run%20on-Apify%20Store-00C853?style=for-the-badge)](https://apify.com/parsekit/clean-screenshot-pdf-generator)
[![Pricing](https://img.shields.io/badge/Pricing-$0.003%20%2F%20page-EF4444?style=for-the-badge)](https://apify.com/parsekit/clean-screenshot-pdf-generator)

---

## Why Use This API?

- **3-Layer Cookie / GDPR Banner Killer**: Blocks major CMP scripts at the network layer, clicks standard dismiss/reject buttons, injects clean CSS overlays, and unlocks frozen `overflow: hidden` scrollbars.
- **Simultaneous Screenshot + PDF (`png+pdf`, `webp+pdf`, `jpeg+pdf`)**: Export both crisp full-page images and print-ready A4/Letter PDFs in one render pass for the same **`$0.003 / page`** rate (`$0` start fee).
- **Zero Blank Lazy-Loaded Images**: Smoothly scrolls down the page (with infinite-scroll safety cap) and waits for images and web fonts before capturing.
- **Dark Mode, Device Presets & Element Capture**: Emulate `desktop`, `desktop_hd`, `laptop`, `tablet`, `mobile`, `dark` mode, or capture a single CSS selector (`elementSelector`).
- **Zero-Risk Billing**: Failed loads, timeouts, HTTP 4xx/5xx error pages (when `skipErrorPages: true`), and empty inputs always cost **`$0.00`**.

---

## Quick Start

1. Get a free Apify API token at [apify.com](https://apify.com/parsekit/clean-screenshot-pdf-generator).
2. Set `APIFY_TOKEN`:

```bash
export APIFY_TOKEN="apify_api_..."
```

### Python (Download Clean PNG + PDF Locally)

```bash
pip install -r requirements.txt
python examples/python_capture.py
```

See [`examples/python_capture.py`](./examples/python_capture.py).

### Node.js (ESM)

```bash
npm install
node examples/node_capture.mjs
```

See [`examples/node_capture.mjs`](./examples/node_capture.mjs).

### Direct REST API (`curl`)

```bash
bash examples/curl_capture.sh
```

### AI Agents & MCP (Claude Desktop, Cursor, ChatGPT, n8n)

See [`examples/mcp_claude_cursor.json`](./examples/mcp_claude_cursor.json) to connect `parsekit/clean-screenshot-pdf-generator` via the official Apify MCP Server.

---

## Sample Output

See [`examples/sample_output.json`](./examples/sample_output.json).

---

## More APIs by ParseKit

Explore all low-noise, pay-only-for-valid-results APIs on **[ParseKit's Apify Store Profile](https://apify.com/parsekit)**:

| API / Actor | Examples Repo | Pricing |
| :--- | :--- | :--- |
| [Google Play Reviews API & Filter Scraper](https://apify.com/parsekit/google-play-reviews-filter-scraper) | [google-play-reviews-api-examples](https://github.com/parsekit-labs/google-play-reviews-api-examples) | **$0.08 / 1,000** matched reviews |
| [Sitemap & JS Broken Link Checker API](https://apify.com/parsekit/sitemap-js-broken-link-checker) | [broken-link-checker-api-examples](https://github.com/parsekit-labs/broken-link-checker-api-examples) | **$0.50 / 1K** HTTP · **$3.00 / 1K** JS |
| [Clean Website Screenshot & PDF API](https://apify.com/parsekit/clean-screenshot-pdf-generator) | [screenshot-pdf-api-examples](https://github.com/parsekit-labs/screenshot-pdf-api-examples) | **$0.003 / page** (PNG + PDF) |

## License

MIT
