---
title: "Xianyu (Goofish) Data API (2026): Second-Hand Listing Search, Prices & Item Details | FeedMCP"
description: "Third-party Xianyu (Goofish) API, no account needed: search second-hand listings by newest or price with a price range (20 a page, $0.025), and read one listing's description, condition, sold status, wants, views and seller record ($0.025), everything a seller has for sale ($0.003) and trending searches ($0.003). Failures free; $0.10 trial."
canonical: "https://feedmcp.com/apis/xianyu/"
---
[Data APIs](../apis.md) / Xianyu (Goofish)


# Xianyu (Goofish) data API

Call 4 public Xianyu (Goofish) endpoints over one unified REST API and hosted MCP server — covering products, search and trending from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No Xianyu (Goofish) account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 4 endpoints

### Products (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Xianyu listing search](https://feedmcp.com/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search second-hand listings on Xianyu (Goofish): title, price, location, how many want it, labels, posting time, seller name and image, by newest or price, with a price range, 20 a page, page by page | $0.025 |
| [Xianyu listing](https://feedmcp.com/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One Xianyu (Goofish) listing: title, description, price, condition, sold or not, wants, views and favorites, location, shipping fee, posting time, images, attributes, and how many items the seller lists and has sold | $0.025 |
| [Xianyu seller listings](https://feedmcp.com/apis/xianyu/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What one Xianyu (Goofish) seller has for sale: title, price, wants, free shipping or not, condition and other labels, image, and how many items are listed in all, 10 a page, up to 20 pages | $0.003 |

### Trending (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Xianyu trending searches](https://feedmcp.com/apis/xianyu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The trending searches on Xianyu (Goofish) right now, about 10, with rank; feed them straight into product search | $0.003 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Xianyu (Goofish) MCP server guide](https://feedmcp.com/mcp/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What does a used iPhone 15 Pro 256 GB cost on Xianyu now? Give me the median and the range."
- "Find used cameras on Xianyu between 500 and 3000 yuan, newest first."
- "Show the condition, interest and seller record of this Xianyu listing."
- "What else does the seller of this Xianyu listing have for sale? Sort it by price."
- "What is trending on Xianyu now, and what do those items sell for?"

## Questions

### How much does the Xianyu (Goofish) API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Xianyu (Goofish) account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A listing ID is the number after goofish.com/item?id= ; the link itself works too. A seller ID is shop.id in listing results.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Xianyu (Goofish)?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/xianyu/](https://feedmcp.com/apis/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
