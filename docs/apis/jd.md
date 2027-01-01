---
title: "JD.com Data API (2026): Product Search, Prices, Shop Products & Reviews | FeedMCP"
description: "Third-party JD.com API, no JD account needed: keyword product search with prices, shops, review counts and positive-review rate (20 a page, $0.03), product details with price and stock ($0.01), price, stock and purchase limit of every variant ($0.0038 each), plus reviews you can filter to negative ones and sort by newest ($0.025), and everything a shop sells ($0.0079). Failures free; $0.10 trial."
canonical: "https://feedmcp.com/apis/jd/"
---
[Data APIs](../apis.md) / JD.com


# JD.com data API

Call 6 public JD.com endpoints over one unified REST API and hosted MCP server — covering products, reviews and search from **$0.0038/call**, pay per call with no subscription and **$0.00 charged on failures**. No JD.com account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 6 endpoints

### Products and reviews (6)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [JD.com product search](https://feedmcp.com/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search JD.com products by keyword: title, price, review count, positive-review rate, shop, JD-operated or not, promotion and image, 20 a page, page by page | $0.03 |
| [JD.com product](https://feedmcp.com/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One JD.com product: title, price, brand, stock, shop, sold by JD or not, the product ID and image of every variant, and specs such as model and barcode; most also have review count, positive rate and service guarantees | $0.01 |
| [JD.com product variants](https://feedmcp.com/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One row per variant (SKU) of a JD.com product: variant name, price, flash-sale or subsidy price, in stock or not, stock, purchase limit, delivery promise, image and shop. Billed per variant returned | $0.0038 per item ($0.0038–0.076 a call) |
| [JD.com product reviews](https://feedmcp.com/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A JD.com product's buyer reviews: text, stars, time, variant bought, images, videos and follow-up review, filterable by positive, negative, with photos or with follow-up, about 10 a page, page by page | $0.025 |
| [JD.com shop products](https://feedmcp.com/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Everything a JD.com shop sells: title, link, image, shop name and whether JD sells it itself, newest first, about 20 a page, page by page. No prices: look those up by id with the JD.com product endpoint | $0.0079 |
| [JD.com product description images](https://feedmcp.com/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Every picture in the description of a JD.com product, as image links in page order, all in one call | $0.025 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [JD.com MCP server guide](https://feedmcp.com/mcp/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Search JD.com for vacuum flasks and table the top 20 by price, shop, review count and positive-review rate."
- "Show the price, stock and variants of this JD.com product."
- "Read the negative reviews of this JD.com product and list the five most common complaints."
- "Which recent reviews of this JD.com product have a follow-up, and what does it say?"
- "Table the price and availability of every variant of this JD.com product."
- "List what this JD.com shop has added recently."

## Questions

### How much does the JD.com API cost?

From $0.0038 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a JD.com account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A product ID is the number after item.jd.com/ in a product link; the link itself works too.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read JD.com?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/jd/](https://feedmcp.com/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
