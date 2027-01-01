---
title: "Taobao & Tmall Data API (2026): Product Search, Prices, Variants & Stock | FeedMCP"
description: "Third-party Taobao & Tmall API and hosted MCP, no account or Open Platform approval: keyword search with price after coupon, list price, shop and location (about 20 a page, $0.0209), and product details by ID, Taobao or Tmall link or e.tb.cn share link, with page price, price and stock of every variant, images and shop name ($0.007). Failures free; $0.10 trial."
canonical: "https://feedmcp.com/apis/taobao/"
---
[Data APIs](../apis.md) / Taobao


# Taobao data API

Call 2 public Taobao endpoints over one unified REST API and hosted MCP server — covering products and search from **$0.007/call**, pay per call with no subscription and **$0.00 charged on failures**. No Taobao account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 2 endpoints

### Products (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Taobao product search](https://feedmcp.com/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search Taobao and Tmall products by keyword: title, price after coupon, list price, shop, location, Tmall or not, free shipping and image, about 20 a page, up to 50 pages. Most prices are affiliate prices after coupon, often below the product page; for the page price, look the id up with the Taobao product endpoint | $0.0209 |
| [Taobao product](https://feedmcp.com/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One Taobao or Tmall product: title, page price, price and stock of each variant, images, description pictures and shop name, plus list price, price after coupon, units sold, brand, attributes and location when the page shows them | $0.007 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Taobao MCP server guide](https://feedmcp.com/mcp/taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Search Taobao for wireless earbuds, list price after coupon, shop and location, then check the page price of the top 3."
- "What does this Taobao product cost now, and how much stock does each variant have?"
- "List the main and description image links of this Tmall product."
- "Compare the price of the same flask on Taobao and JD.com."

## Questions

### How much does the Taobao API cost?

From $0.007 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Taobao account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A product ID is the number after id= in a Taobao or Tmall product link; the link itself or an e.tb.cn share link works too.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Taobao?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/taobao/](https://feedmcp.com/apis/taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
