---
title: "Shopee Data API (2026): Product Search, Variants & Buyer Reviews in 9 Stores | FeedMCP"
description: "Third-party Shopee API & hosted MCP, no account needed: keyword search in Singapore, Malaysia, Thailand, the Philippines, Vietnam, Indonesia, Taiwan and Brazil with price range and order ($0.0099); description, variant availability, attributes and shop ($0.003); and buyer reviews by star rating with photos and seller replies ($0.0203). Failures free; $0.10 trial."
canonical: "https://feedmcp.com/apis/shopee/"
---
[Data APIs](../apis.md) / Shopee


# Shopee data API

Call 3 public Shopee endpoints over one unified REST API and hosted MCP server — covering products, reviews and search from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No Shopee account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 3 endpoints

### Products and reviews (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Shopee search](https://feedmcp.com/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search Shopee products by keyword: title, price, image and location, in 8 stores (Singapore, Malaysia, Thailand, Philippines, Vietnam, Indonesia, Taiwan and Brazil), with price range and order; returns the first 20. Units sold and rating are missing in most stores; Brazil has them | $0.0099 |
| [Shopee product content](https://feedmcp.com/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One Shopee product: title, description, brand, category, which variants are in stock, attributes, images, video and the shop (rating, followers, number of products), in 9 country stores. No price or units sold: use the search for prices | $0.003 |
| [Shopee product reviews](https://feedmcp.com/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A Shopee product's buyer reviews: stars, text, date, variant bought, photos, video and the seller's reply, about 20 a page, page by page. They run from 5 stars down to 1, so use rating to read the bad ones; many buyers leave stars without text | $0.0203 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Shopee MCP server guide](https://feedmcp.com/mcp/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Search Shopee Malaysia for wireless earbuds, cheapest first."
- "Which variants does this Shopee product have, and which are in stock?"
- "Read the 1- and 2-star reviews of this Shopee product and sum up the complaints."
- "Compare the price of this bottle on Shopee in Singapore, Thailand and Vietnam."

## Questions

### How much does the Shopee API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Shopee account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A product ID is written as shop ID.item ID, such as 365724912.9329460325: it is the id in search results, and goes together with country; a product link is simpler and sets the country store.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Shopee?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/shopee/](https://feedmcp.com/apis/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
