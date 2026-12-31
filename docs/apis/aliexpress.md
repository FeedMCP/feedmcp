---
title: "AliExpress Data API (2026): Product Search, Prices, Variants, Shipping & Reviews | FeedMCP"
description: "Third-party AliExpress API & hosted MCP, no seller or affiliate account, $0.006/call: product search by sales or price; product details with price and stock of each variant, shipping and store for the country and currency you choose; and buyer reviews with translation, original text and photos. Failures free; $0.10 trial."
canonical: "https://feedmcp.com/apis/aliexpress/"
---
[Data APIs](../apis.md) / AliExpress


# AliExpress data API

Call 3 public AliExpress endpoints over one unified REST API and hosted MCP server — covering products, reviews and search from **$0.006/call**, pay per call with no subscription and **$0.00 charged on failures**. No AliExpress account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 3 endpoints

### Products and reviews (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [AliExpress search](https://feedmcp.com/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search AliExpress products by keyword: title, price, list price, rating, units sold and images, by sales or price, about 20 in one call, with no further pages | $0.006 |
| [AliExpress product](https://feedmcp.com/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One AliExpress product: title, description, price, list price, rating, review count, units sold, price and stock of each variant, shipping fee and origin, specs, images, video and store, for the destination country and currency you choose | $0.006 |
| [AliExpress product reviews](https://feedmcp.com/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An AliExpress product's buyer reviews: English translation and original text, stars, date, variant bought, buyer country, photos, helpful votes and follow-up review, 20 a page, page by page | $0.006 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [AliExpress MCP server guide](https://feedmcp.com/mcp/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Search AliExpress for phone cases by sales and table price, rating and units sold."
- "Show the price, stock and shipping fee of every variant of this AliExpress product."
- "Read the reviews of this AliExpress product and summarize the complaints by country."

## Questions

### How much does the AliExpress API cost?

From $0.006 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need an AliExpress account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A product ID is the number after /item/ in a product link; the link itself works too.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read AliExpress?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/aliexpress/](https://feedmcp.com/apis/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
