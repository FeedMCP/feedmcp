---
title: "Alibaba.com Data API (2026): Supplier Search, Price Tiers, MOQ & Certificates | FeedMCP"
description: "Third-party Alibaba.com API & hosted MCP, no account needed: wholesale product search with quantity price tiers, minimum order, units sold and supplier country, years and rating, 48 a page ($0.006), and product details with variants, specs, certificates and on-time delivery rate ($0.003). Failures free; $0.10 trial."
canonical: "https://feedmcp.com/apis/alibaba/"
---
[Data APIs](../apis.md) / Alibaba.com


# Alibaba.com data API

Call 2 public Alibaba.com endpoints over one unified REST API and hosted MCP server — covering products and search from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No Alibaba.com account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 2 endpoints

### Products (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Alibaba.com search](https://feedmcp.com/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search wholesale products on Alibaba.com: title, price range, quantity tiers, minimum order, units sold, certificates, and the supplier with country, years and rating, by sales, price range or supplier country, 48 a page, up to 10 pages | $0.006 |
| [Alibaba.com product](https://feedmcp.com/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One Alibaba.com product: title, description, price range, quantity tiers, minimum order, units sold, variants, specs, certificates, images, video and ships-from country, plus the supplier's years, rating, review count and on-time delivery rate | $0.003 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Alibaba.com MCP server guide](https://feedmcp.com/mcp/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Search Alibaba.com for yoga mats and table price tiers, minimum order and supplier rating."
- "Find LED strip suppliers in Vietnam on Alibaba.com, sorted by sales."
- "Show the certificates and on-time delivery rate of this Alibaba.com product."

## Questions

### How much does the Alibaba.com API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need an Alibaba.com account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A product ID is the number before .html at the end of a product link; the link itself works too.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Alibaba.com?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/alibaba/](https://feedmcp.com/apis/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
