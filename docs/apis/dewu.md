---
title: "Dewu (POIZON) Data API (2026): Sneaker Search, Prices by Size & Style Codes | FeedMCP"
description: "Third-party Dewu (POIZON) API & hosted MCP, no account needed: lowest and highest CNY price, official retail price, style code, brand and sizes by product ID or share link ($0.025); keyword or style-code search on POIZON, the international store (20 a page, $0.0159), and the KRW price and availability of every size ($0.003). Failures free; $0.10 trial."
canonical: "https://feedmcp.com/apis/dewu/"
---
[Data APIs](../apis.md) / Dewu (POIZON)


# Dewu (POIZON) data API

Call 3 public Dewu (POIZON) endpoints over one unified REST API and hosted MCP server — covering products and search from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No Dewu (POIZON) account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 3 endpoints

### Products (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Dewu (POIZON) search](https://feedmcp.com/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search POIZON, Dewu's international store, by keyword or style code: English title, style code, brand, category, release date, lowest price, units sold and image, 20 a page, page by page. Prices are in Korean won; keywords work in Chinese and English | $0.0159 |
| [Dewu (POIZON) price by size](https://feedmcp.com/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Price and availability of every size of one product on POIZON, Dewu's international store, plus the highest price, style code, brand, release date, specs and images. Prices are in Korean won; the spu_id it returns works with the Dewu product price endpoint for the price in CNY | $0.003 |
| [Dewu (POIZON) product price](https://feedmcp.com/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One Dewu product: lowest and highest price, official retail price, style code, brand, category, every size and images. Prices are in CNY from Dewu in China; the price and stock of each size are not included | $0.025 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Dewu (POIZON) MCP server guide](https://feedmcp.com/mcp/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What does this pair cost on Dewu now, and is it above or below retail?"
- "Show the style code, brand and every size of this Dewu product."
- "Take the style code of this pair and compare prices on Dewu and Xianyu."
- "Search Dewu for adidas samba by sales and show the price of every size of the top pair."

## Questions

### How much does the Dewu (POIZON) API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Dewu (POIZON) account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A Dewu product ID (SPU) is the number after spuId= in a product link; the product link or a share link works too. Product search returns international-store IDs: use those with the price-by-size endpoint, which also gives the matching SPU.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Dewu (POIZON)?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/dewu/](https://feedmcp.com/apis/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
