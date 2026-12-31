---
title: "Temu Data API (2026): Product Search, Prices, Units Sold & Variant Stock | FeedMCP"
description: "Third-party Temu API & hosted MCP for the US store: product search with price, rating and units sold, sorted by sales or price ($0.006), and product details with price and stock of each variant, specs, video and shop sales ($0.01). Failures free; $0.10 trial."
canonical: "https://feedmcp.com/apis/temu/"
---
[Data APIs](../apis.md) / Temu


# Temu data API

Call 2 public Temu endpoints over one unified REST API and hosted MCP server — covering products and search from **$0.006/call**, pay per call with no subscription and **$0.00 charged on failures**. No Temu account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 2 endpoints

### Products (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Temu search](https://feedmcp.com/apis/temu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search Temu products (US store): title, price, list price, rating, review count, units sold, shop ID and image, by sales, newest or price, about 20 in one call, with no further pages | $0.006 |
| [Temu product](https://feedmcp.com/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One Temu product: title, price, list price, rating, review count, units sold, category, price and stock of each variant, specs, images, video, and the shop's rating, followers and total sales | $0.01 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Temu MCP server guide](https://feedmcp.com/mcp/temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Search Temu for water bottles by sales and list price and rating."
- "Show the price and stock of every variant of this Temu product."
- "Compare phone case prices on Temu and Amazon."

## Questions

### How much does the Temu API cost?

From $0.006 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Temu account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A product ID is the number after goods_id= or -g- in a product link; the link itself works too.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Temu?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/temu/](https://feedmcp.com/apis/temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
