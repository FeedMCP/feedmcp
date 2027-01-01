---
title: "Amazon Product Data API (2026): Search, Price History, Offers, Reviews & Best Sellers | FeedMCP"
description: "Third-party Amazon API & hosted MCP, no Amazon account or PA-API approval: keyword search ($0.01), product details by ASIN (price, rating, stock, best seller rank, features), the reviews shown on the product page, and category best sellers in 11 stores, $0.006/call; price history with the lowest price on record ($0.025); units the default seller has left on amazon.com ($0.0087); plus, for the US store, whole categories ($0.03), everything a seller has for sale ($0.003) and every seller of a product with its price ($0.025). Failures free."
canonical: "https://feedmcp.com/apis/amazon/"
---
[Data APIs](../apis.md) / Amazon


# Amazon data API

Call 9 public Amazon endpoints over one unified REST API and hosted MCP server — covering products, reviews and search from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No Amazon account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 9 endpoints

### Products and reviews (9)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Amazon search](https://feedmcp.com/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search Amazon products by keyword in 11 country stores: title, price, list price, rating, review count and image, 10 a page, page by page | $0.01 |
| [Amazon product](https://feedmcp.com/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One Amazon product by ASIN or link: title, brand, price, list price, rating, review count, stock, category, best-seller ranks, bullet points, images and seller | $0.006 |
| [Amazon price history](https://feedmcp.com/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | How the price of an Amazon product has moved: one row a day with Buy Box, Amazon, lowest new and lowest new FBA prices, plus the lowest and highest price on record with their dates, and the current price, rating and stock, up to 10 years back | $0.025 |
| [Amazon offers](https://feedmcp.com/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Every seller of one Amazon US product: price, condition, who ships it, delivery note, seller rating and positive feedback, and which one holds the Buy Box, about 10 at a time | $0.025 |
| [Amazon product stock](https://feedmcp.com/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | How many units the default seller of an Amazon US product has left right now: the exact count when it can be counted, a lower bound when the seller limits purchases or has 999 or more, plus the purchase limit. No title or price | $0.0087 |
| [Amazon seller products](https://feedmcp.com/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What an Amazon US seller has for sale: title, price, list price, rating, units bought in the past month, deal labels and image, about 16 a page, page by page | $0.003 |
| [Amazon product reviews](https://feedmcp.com/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The buyer reviews shown on an Amazon product page: title, text, stars, date, helpful votes and verified purchase, usually about ten | $0.006 |
| [Amazon best sellers](https://feedmcp.com/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The Amazon Best Sellers list of a category: rank, product, price, rating, review count and image, 20 a page, page by page | $0.006 |
| [Amazon category products](https://feedmcp.com/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Products in an Amazon US category: title, price, rating, review count, units bought in the past month, sponsored or not, best-seller rank and image, 24 a page, page by page | $0.03 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Amazon MCP server guide](https://feedmcp.com/mcp/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Search Amazon for water bottles and table price, rating and review count."
- "Show the price, rating, best seller rank and key features of this Amazon product."
- "How has the price of this Amazon product moved in the last six months, and is it near its lowest ever?"
- "Which sellers offer this Amazon product, and at what price?"
- "Get the Amazon US best sellers in kitchen and table the top 20 by price and rating."
- "Compare these three ASINs on price, rating and what reviewers complain about."
- "How many units of this Amazon product are left in stock?"

## Questions

### How much does the Amazon API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need an Amazon account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A product ID is the ASIN: the 10 letters and digits after /dp/ in a product link; the link itself works too, and sets the country store. A seller ID starts with A and follows seller= or me= in a link.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Amazon?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/amazon/](https://feedmcp.com/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
