---
title: "eBay Data API (2026): Sold Listings, Live Search & Item Details on 13 Sites | FeedMCP"
description: "Third-party eBay API & hosted MCP, no developer account: sold listings with sold price and date ($0.006), live search by condition and price ($0.006), and item details with specifics, units sold and seller feedback ($0.003). 13 country sites; failures free."
canonical: "https://feedmcp.com/apis/ebay/"
---
[Data APIs](../apis.md) / eBay


# eBay data API

Call 3 public eBay endpoints over one unified REST API and hosted MCP server — covering products and search from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No eBay account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 3 endpoints

### Products (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [eBay search](https://feedmcp.com/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search live eBay listings on 13 country sites: title, price, condition, shipping, seller and image, filterable by condition and price, 20 a page, page by page | $0.006 |
| [eBay sold listings](https://feedmcp.com/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What recently sold on eBay for a keyword: sold price, shipping, sale date, condition, seller and image, on 13 country sites, looking back as many days as you set, 20 a page, page by page | $0.006 |
| [eBay item](https://feedmcp.com/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One eBay item: title, price, condition, Buy It Now or auction, stock, units sold, brand, category, item specifics, images, location, shipping, and the seller's feedback score and positive rate | $0.003 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [eBay MCP server guide](https://feedmcp.com/mcp/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What has this camera sold for on eBay in the last 30 days? Give me the median."
- "Search eBay UK for refurbished iPhone 13 and list prices and sellers."
- "Show the item specifics, units sold and seller feedback of this eBay item."

## Questions

### How much does the eBay API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a eBay account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

An item ID is the number after /itm/ in an item link; the link itself works too, and sets the country site.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read eBay?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/ebay/](https://feedmcp.com/apis/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
