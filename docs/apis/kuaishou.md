---
title: "Kuaishou API: 9 endpoints, pay per call | FeedMCP"
description: "Kuaishou data API: posts, comments, accounts, shop products, search and trending, from $0.003 a call."
canonical: "https://feedmcp.com/apis/kuaishou/"
---
[Data APIs](../apis.md) / Kuaishou


# Kuaishou data API

Call 9 public Kuaishou endpoints over one unified REST API and hosted MCP server — covering posts, comments, accounts, shop products, search and trending from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No Kuaishou account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 9 endpoints

### Posts (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Kuaishou video search](https://feedmcp.com/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search Kuaishou videos by keyword, with plays, likes and comments | $0.03 |
| [Kuaishou video](https://feedmcp.com/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One video: caption, cover, duration, author, plays, likes, comments, shares and saves | $0.003 |
| [Kuaishou account videos](https://feedmcp.com/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An account's videos, newest first, with plays, page by page | $0.03 |

### Comments (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Kuaishou video comments](https://feedmcp.com/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Comments under a video: text, time, commenter, likes and replies, page by page | $0.003 |
| [Kuaishou comment replies](https://feedmcp.com/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Replies under one Kuaishou comment: text, time, author and likes, page by page | $0.003 |

### Accounts (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Kuaishou profile](https://feedmcp.com/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An account: name, Kuaishou ID, bio, avatar, verification, followers, following, videos and likes | $0.03 |
| [Kuaishou account search](https://feedmcp.com/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find Kuaishou accounts by keyword: numeric user ID, name, avatar, bio, verification, followers and videos, 20 a page | $0.03 |

### Shop (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Kuaishou Shop best sellers](https://feedmcp.com/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The products selling best on Kuaishou right now, the whole list in one call (up to 50): rank, title, price, popularity, positive review rate, shop ID and image | $0.003 |

### Trending (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Kuaishou trending](https://feedmcp.com/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Kuaishou trending terms and their heat right now | $0.003 |

## A typical use and its bill

One page of comments under a Kuaishou post (the platform decides how many, usually 10–40): $0.003 a page, billed per page.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Kuaishou MCP server guide](https://feedmcp.com/mcp/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What are people complaining about under this Kuaishou post? Top 20 by likes."
- "How did this Kuaishou account's last 10 posts do?"
- "What is trending on Kuaishou right now?"

## Questions

### How much does the Kuaishou API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Kuaishou account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A video ID is the 3x… code after photoId= in a share link; an account is the numeric user ID (author.id in a video).

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Kuaishou?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [MediaCrawler keeps breaking or requiring login—what is a reliable API alternative?](https://feedmcp.com/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/kuaishou/](https://feedmcp.com/apis/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
