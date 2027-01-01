---
title: "1688 Data API (2026): Product Search, Factory Search, Image Search & Wholesale Prices | FeedMCP"
description: "Third-party 1688 API, no account needed: supplier product search with sorting, price range and city filters ($0.01), product details with wholesale prices, variants, stock and minimum order ($0.01), buyer reviews ($0.025), image search ($0.025), factory search with floor area, staff and fulfilment rate ($0.025), what a factory sells with price tiers ($0.0079), shops, shop products and factory profiles. Failures free; $0.10 trial."
canonical: "https://feedmcp.com/apis/alibaba1688/"
---
[Data APIs](../apis.md) / 1688


# 1688 data API

Call 9 public 1688 endpoints over one unified REST API and hosted MCP server — covering products, reviews, shops and search from **$0.006/call**, pay per call with no subscription and **$0.00 charged on failures**. No 1688 account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 9 endpoints

### Products and reviews (6)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [1688 product search](https://feedmcp.com/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search wholesale products on 1688: title, starting price, minimum order, units sold, repurchase rate, supplier and image, filterable by price and city, 20 a page, page by page | $0.01 |
| [1688 product](https://feedmcp.com/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One 1688 product: title, price range, minimum order, stock, units sold, price and stock of each variant, attributes, images, ship-from city, shipping fee and supplier | $0.01 |
| [1688 product reviews](https://feedmcp.com/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A 1688 product's buyer reviews: text, stars, time, variant and quantity bought, and photos, filterable by positive, neutral, negative, with photos or with text, up to 20 a page | $0.025 |
| [1688 image search](https://feedmcp.com/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Pass the link of a product photo and get the 5 closest products on 1688: title, price, minimum order, orders, supplier and image | $0.025 |
| [1688 shop products](https://feedmcp.com/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What a 1688 shop sells: title, price, list price, minimum order, units sold, listing date and image, by sales, price or newest, 40 a page, up to 10 pages | $0.025 |
| [1688 factory products](https://feedmcp.com/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What a 1688 factory sells: title, price, price by quantity, minimum order, units sold in the last year, listing date, feature tags and image, 20 a page, up to 10 pages | $0.0079 |

### Shops and factories (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [1688 shop](https://feedmcp.com/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One 1688 shop: name, service rating, followers, years on the platform, supplier badges, buyers' impression tags and basic facts; the link of any product it sells works too | $0.006 |
| [1688 factory search](https://feedmcp.com/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find source factories on 1688 by product: name, city, main products, floor area, staff, years on 1688, repurchase, response and fulfilment rates, audits and certificates, rankings and a few of their products, about 20 a page, page by page | $0.025 |
| [1688 factory profile](https://feedmcp.com/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One 1688 factory: address, founding date, staff, floor area, production lines and equipment, yearly sales, processing modes, minimum order, certificates and audits, repurchase, response and fulfilment rates, rankings and business registration | $0.006 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [1688 MCP server guide](https://feedmcp.com/mcp/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Find vacuum flask suppliers on 1688, sorted by sales, with price, minimum order and supplier."
- "Find the same product on 1688 from this picture and sort by price."
- "Show the wholesale price and stock of every variant of this 1688 product."
- "What do the neutral and negative reviews of this 1688 product say?"
- "Find factories on 1688 that make camping wagons and table city, floor area, staff and fulfilment rate."
- "What does this 1688 factory sell? List price tiers and units sold in the last year."

## Questions

### How much does the 1688 API cost?

From $0.006 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a 1688 account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A product ID is the number after /offer/ in a product link; the link itself works too.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read 1688?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/alibaba1688/](https://feedmcp.com/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
