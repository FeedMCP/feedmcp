---
title: "Weibo API: 8 endpoints, pay per call | FeedMCP"
description: "Weibo data API: posts, comments, accounts, search and trending, from $0.002 a call."
canonical: "https://feedmcp.com/apis/weibo/"
---
[Data APIs](../apis.md) / Weibo


# Weibo data API

8 Weibo endpoints: posts, comments, accounts, search and trending, from $0.002 a call. Failures are free. No Weibo account needed.

## The 8 endpoints

### Posts (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Weibo post](https://feedmcp.com/apis/weibo/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One Weibo post: full text, time, author, reposts, comments and likes | $0.002 |
| [Weibo user posts](https://feedmcp.com/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A user's posts, newest first, page by page | $0.002 |
| [Weibo realtime search](https://feedmcp.com/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search the latest Weibo posts by keyword, page by page | $0.003 |

### Comments (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Weibo post comments](https://feedmcp.com/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Comments under a Weibo post: text, time, commenter and likes, page by page | $0.002 |
| [Weibo comment replies](https://feedmcp.com/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Replies under one Weibo comment: text, time, author and likes, page by page | $0.002 |

### Accounts (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Weibo user profile](https://feedmcp.com/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A user: name, bio, avatar, verification, followers, following and posts | $0.002 |
| [Weibo account search](https://feedmcp.com/apis/weibo/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find Weibo accounts by keyword: UID, name, avatar, profile link and followers, 20 a page | $0.002 |

### Trending (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Weibo trending searches](https://feedmcp.com/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The top 50 Weibo trending searches right now: rank, heat and label, overall or by category | $0.002 |

## A typical use and its bill

The first 100 comments under one Weibo post: 20 a page, 5 pages, 5 × $0.002 = **$0.01**.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Weibo MCP server guide](https://feedmcp.com/mcp/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What are people complaining about under this Weibo post? Top 20 by likes."
- "How did this Weibo account's last 10 posts do?"
- "What is trending on Weibo right now?"

## Questions

### How much does the Weibo API cost?

From $0.002 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Weibo account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A post ID is the number or code in a post link; a user ID is the number after /u/.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Weibo?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [How to use TikHub-style Douyin, Xiaohongshu and TikTok endpoints in Claude or Cursor via a hosted MCP server?](https://feedmcp.com/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can AI read Zhihu Q&As, Zhihu Hot List and Weibo trending posts & comments?](https://feedmcp.com/answers/can-ai-read-zhihu-and-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [MediaCrawler keeps breaking or requiring login—what is a reliable API alternative?](https://feedmcp.com/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Weibo scraper cookies keep expiring—what is a stable API alternative?](https://feedmcp.com/answers/weibo-cookie-expired-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/weibo/](https://feedmcp.com/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
