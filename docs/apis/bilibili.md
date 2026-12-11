---
title: "Bilibili Data API (2026): Video Search, Views/Coins/Favorites & Comments | FeedMCP"
description: "No-WBI, no-412 Bilibili API (8 endpoints): keyword video search ($0.003), BV video details (views, coins, favorites), paginated comments & replies, creator uploads and trending ($0.002). Failures free; $0.10 trial."
canonical: "https://feedmcp.com/apis/bilibili/"
---
[Data APIs](../apis.md) / Bilibili


# Bilibili data API

Call 8 public Bilibili endpoints over one unified REST API and hosted MCP server — covering posts, comments, accounts, search and trending from **$0.002/call**, pay per call with no subscription and **$0.00 charged on failures**. No Bilibili account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 8 endpoints

### Posts (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Bilibili video](https://feedmcp.com/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One video: title, description, cover, length, uploader, plays, likes, coins, favorites, danmaku and comments | $0.002 |
| [Bilibili uploader videos](https://feedmcp.com/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An uploader's videos, newest first, page by page | $0.002 |
| [Bilibili video search](https://feedmcp.com/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search videos by keyword, ordered by relevance, most played or newest | $0.003 |

### Comments (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Bilibili video comments](https://feedmcp.com/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Comments under a video: text, time, commenter, likes and reply count, page by page | $0.002 |
| [Bilibili comment replies](https://feedmcp.com/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Replies under one Bilibili comment: text, time, author and likes, page by page | $0.002 |

### Accounts (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Bilibili uploader profile](https://feedmcp.com/apis/bilibili/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An uploader: name, bio, avatar, verification and level | $0.002 |
| [Bilibili account search](https://feedmcp.com/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find Bilibili accounts by keyword: UID, name, avatar and followers, 20 a page | $0.002 |

### Trending (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Bilibili trending searches](https://feedmcp.com/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Bilibili trending search terms right now | $0.002 |

## A typical use and its bill

One page of comments under a Bilibili post (the platform decides how many, usually 10–40): $0.002 a page, billed per page.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Bilibili MCP server guide](https://feedmcp.com/mcp/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What are people complaining about under this Bilibili post? Top 20 by likes."
- "How did this Bilibili account's last 10 posts do?"
- "What is trending on Bilibili right now?"

## Questions

### How much does the Bilibili API cost?

From $0.002 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Bilibili account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

Videos take the BV ID; users take the UID after space.bilibili.com/.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Bilibili?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Guide：Does Bilibili Have an API? Python Guide for Video Search, Coins, Favorites & Comments (2026)](https://feedmcp.com/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can AI read Bilibili videos, comments, creator uploads and trending charts?](https://feedmcp.com/answers/can-ai-read-bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export Bilibili video comments and nested replies?](https://feedmcp.com/answers/export-bilibili-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [MediaCrawler keeps breaking or requiring login—what is a reliable API alternative?](https://feedmcp.com/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I fix Bilibili API error -412 or -352 anti-bot blocks?](https://feedmcp.com/answers/bilibili-error-412-and-352/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/bilibili/](https://feedmcp.com/apis/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
