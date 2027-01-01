---
title: "Shopify Store Data API (2026): Full Catalog, Prices, Variants & New Arrivals | FeedMCP"
description: "Third-party Shopify data API & hosted MCP, $0.003/call: pass a store address and list its whole catalog, newest first, with price, compare-at price, every variant with SKU and stock, vendor, tags, description, images and publish time, up to 100 products a page. No store access token needed; failures free, $0.10 trial."
canonical: "https://feedmcp.com/apis/shopify/"
---
[Data APIs](../apis.md) / Shopify


# Shopify data API

Call 1 public Shopify endpoints over one unified REST API and hosted MCP server — covering products from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No Shopify account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/shopify/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 1 endpoints

### Products (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Shopify store products](https://feedmcp.com/apis/shopify/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The whole catalog of a Shopify store, newest first: title, price, compare-at price, every variant with price, SKU and stock, vendor, type, tags, description, images and publish time, up to 100 a page | $0.003 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Shopify MCP server guide](https://feedmcp.com/mcp/shopify/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "List every product and price of this Shopify store."
- "What has this Shopify store launched recently?"
- "Compare prices and discounts for similar products in these two Shopify stores."

## Questions

### How much does the Shopify API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Shopify account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

Pass the store address, such as allbirds.com; its myshopify.com address or store name works too.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Shopify?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/shopify/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/shopify/](https://feedmcp.com/apis/shopify/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
