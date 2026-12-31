---
title: "Facebook API: 7 endpoints, pay per call | FeedMCP"
description: "Facebook data API: posts, comments, accounts, Marketplace listings and search, from $0.003 a call."
canonical: "https://feedmcp.com/apis/facebook/"
---
[Data APIs](../apis.md) / Facebook


# Facebook data API

Call 7 public Facebook endpoints over one unified REST API and hosted MCP server — covering posts, comments, accounts, Marketplace listings and search from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No Facebook account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 7 endpoints

### Posts (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Facebook page posts](https://feedmcp.com/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A public page's posts: text, time, reactions, comments, shares and video views, 3 a page, page by page | $0.006 |
| [Facebook post](https://feedmcp.com/apis/facebook/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One public post: text, image, author, time, reactions, comments, shares and views | $0.006 |

### Comments (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Facebook post comments](https://feedmcp.com/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Comments under a public post: text, time, author, reactions and reply count, 10 a page | $0.006 |

### Accounts (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Facebook page](https://feedmcp.com/apis/facebook/pages/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A public page: name, photo, intro, category, website, followers and likes | $0.006 |

### Transcripts (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Facebook video transcript](https://feedmcp.com/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | What is said in a Facebook video post or reel, as one text; captions first, AI transcription for videos up to two minutes otherwise | $0.006 |

### Marketplace (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Facebook Marketplace search](https://feedmcp.com/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search Facebook Marketplace listings by keyword and city: title, price, city, posting time and image, 20 a page, page by page | $0.006 |
| [Facebook Marketplace listing](https://feedmcp.com/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One Facebook Marketplace listing: title, description, price, condition, city, posting time, sold or not, delivery options, attributes, images and the seller's rating | $0.003 |

## A typical use and its bill

One page of comments under a Facebook post (the platform decides how many, usually 10–40): $0.006 a page, billed per page.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Facebook MCP server guide](https://feedmcp.com/mcp/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What are people complaining about under this Facebook post? Top 20 by likes."
- "How did this Facebook account's last 10 posts do?"
- "Search Facebook for camping gear and give me the 10 posts with the most engagement."

## Questions

### How much does the Facebook API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Facebook account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A public page is the name or number after facebook.com/, or the page link; a post takes its link.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Facebook?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

---

HTML version: https://feedmcp.com/apis/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/facebook/](https://feedmcp.com/apis/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
