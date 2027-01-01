---
title: "Google Shopping API (2026): Search, Store Offers, Reviews & Price History | FeedMCP"
description: "Third-party Google Shopping API & hosted MCP, $0.003/call: one keyword compares prices across stores, with list price, rating, review count, delivery note and deal labels, in 42 countries and regions, filterable by price, 20–40 products a page; then look up the offers of every store, buyer reviews and a year of price history for one product ($0.003/call). Failures and empty results are free; $0.10 trial."
canonical: "https://feedmcp.com/apis/google_shopping/"
---
[Data APIs](../apis.md) / Google Shopping


# Google Shopping data API

Call 4 public Google Shopping endpoints over one unified REST API and hosted MCP server — covering products, reviews and search from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No Google Shopping account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 4 endpoints

### Products and reviews (4)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Google Shopping search](https://feedmcp.com/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search Google Shopping by keyword and compare prices across stores: title, price, list price, store, rating, review count, delivery note, deal labels and image, in 42 countries and regions, filterable by price, 20–40 a page | $0.003 |
| [Google Shopping offers](https://feedmcp.com/apis/google_shopping/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Every store selling one Google Shopping product: price, stock, pre-owned or not, shipping, returns and a link to the store, about 13 stores on the first page and 10 on each next one, in 42 countries and regions | $0.003 |
| [Google Shopping product reviews](https://feedmcp.com/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Buyer reviews of one Google Shopping product, gathered by Google from many sites: title, text, stars, approximate date, reviewer and source site, by star rating or newest first, 20 a page | $0.003 |
| [Google Shopping price history](https://feedmcp.com/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | How the price of one Google Shopping product moved over the past year in each store: latest, lowest and highest price with dates, and every price change, usually for 3–5 stores, in 42 countries and regions | $0.003 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Google Shopping MCP server guide](https://feedmcp.com/mcp/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Search Google Shopping for wireless earbuds and table store, price and rating."
- "Compare the price of the same earbuds on Google Shopping in the US, UK and Germany."
- "Find air fryers between $100 and $200 and list which stores have them on sale."
- "Which store sells these earbuds cheapest now, and what was the lowest price in the past year?"
- "Read the one-star reviews of this product and list the five most common complaints."

## Questions

### How much does the Google Shopping API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Google Shopping account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

Search takes a keyword, with country to pick the country; offers, reviews and price history take the id of a search result whose multi_store is true.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Google Shopping?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/google_shopping/](https://feedmcp.com/apis/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
