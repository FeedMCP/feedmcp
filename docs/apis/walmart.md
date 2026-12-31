---
title: "Walmart Data API (2026): Product Search, Prices, Stock & Customer Reviews | FeedMCP"
description: "Third-party Walmart API & hosted MCP for Walmart.com, no developer account, $0.006/call: product search with price, was price, rating, stock and seller, and up to 40 customer reviews in one call with title, stars, helpful votes and verified purchase. Failures free; $0.10 trial."
canonical: "https://feedmcp.com/apis/walmart/"
---
[Data APIs](../apis.md) / Walmart


# Walmart data API

Call 2 public Walmart endpoints over one unified REST API and hosted MCP server — covering products, reviews and search from **$0.006/call**, pay per call with no subscription and **$0.00 charged on failures**. No Walmart account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 2 endpoints

### Products and reviews (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Walmart search](https://feedmcp.com/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search Walmart.com products by keyword: title, price, was price, rating, review count, in stock or not, seller, category and image, 20–40 a page | $0.006 |
| [Walmart product reviews](https://feedmcp.com/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A Walmart product's buyer reviews: title, text, stars, date, helpful votes and verified purchase, up to 40 in one call, with no further pages | $0.006 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Walmart MCP server guide](https://feedmcp.com/mcp/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Search Walmart for air fryers and table price, rating and seller."
- "Read the reviews of this Walmart product and list the five most common complaints."
- "Compare the price of the same air fryer on Walmart and Amazon."

## Questions

### How much does the Walmart API cost?

From $0.006 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Walmart account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A product ID is the number after /ip/ in a product link; the link itself works too.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Walmart?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/walmart/](https://feedmcp.com/apis/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
