---
title: "Etsy Data API (2026): Listing Search, Shop Listings, Prices, Tags & Stock | FeedMCP"
description: "Third-party Etsy API & hosted MCP, no Etsy developer account: listing search with price, list price, shop rating and review count in 16 currencies, and listing details with description, tags, variants, stock and ships-from country, $0.006/call; plus everything a shop has for sale, $0.003/call. Failures free; $0.10 trial."
canonical: "https://feedmcp.com/apis/etsy/"
---
[Data APIs](../apis.md) / Etsy


# Etsy data API

Call 3 public Etsy endpoints over one unified REST API and hosted MCP server — covering products and search from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No Etsy account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 3 endpoints

### Products (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Etsy search](https://feedmcp.com/apis/etsy/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search Etsy listings: title, price, list price, shop ID, shop rating and review count, and image, by price or newest, in the currency you choose, 20 a page, page by page | $0.006 |
| [Etsy listing](https://feedmcp.com/apis/etsy/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One Etsy listing: title, description, price, list price, stock, rating, review count, variant options, tags, images, category, ships-from country and shop | $0.006 |
| [Etsy shop listings](https://feedmcp.com/apis/etsy/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What an Etsy shop has for sale: title, price, list price and image, plus the shop rating and review count, newest first or by price, up to 48 a page | $0.003 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Etsy MCP server guide](https://feedmcp.com/mcp/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Search Etsy for ceramic mugs and table price, shop rating and review count."
- "Which tags and variants does this Etsy listing use?"
- "What do similar silver rings cost on Etsy?"
- "List the 50 newest listings of this Etsy shop with prices."

## Questions

### How much does the Etsy API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need an Etsy account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A listing ID is the number after /listing/ in a listing link; a shop takes its name, after /shop/ in the link; the links themselves work too.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Etsy?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/etsy/](https://feedmcp.com/apis/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
