---
title: "Threads API: 5 endpoints, pay per call | FeedMCP"
description: "Threads data API: posts, comments, accounts and search, from $0.003 a call."
canonical: "https://feedmcp.com/apis/threads/"
---
[Data APIs](../apis.md) / Threads


# Threads data API

Call 5 public Threads endpoints over one unified REST API and hosted MCP server — covering posts, comments, accounts and search from **$0.003/call**, pay per call with no subscription and **$0.00 charged on failures**. No Threads account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 5 endpoints

### Posts (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Threads post search](https://feedmcp.com/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search posts by keyword, with likes, replies, reposts and quotes | $0.003 |
| [Threads post](https://feedmcp.com/apis/threads/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One post: text, image, author, likes, replies, reposts and quotes | $0.003 |
| [Threads user posts](https://feedmcp.com/apis/threads/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An account's latest posts (one batch, usually 15–30), with likes, replies, reposts and quotes | $0.004 |

### Comments (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Threads post replies](https://feedmcp.com/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The first batch of replies under a post: text, time, author and likes | $0.003 |

### Accounts (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Threads profile](https://feedmcp.com/apis/threads/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An account: name, username, bio, avatar, verification and followers | $0.003 |

## A typical use and its bill

One page of comments under a Threads post (the platform decides how many, usually 10–40): $0.003 a page, billed per page.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Threads MCP server guide](https://feedmcp.com/mcp/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What are people complaining about under this Threads post? Top 20 by likes."
- "How did this Threads account's last 10 posts do?"
- "Search Threads for camping gear and give me the 10 posts with the most engagement."

## Questions

### How much does the Threads API cost?

From $0.003 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Threads account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A post is its link (threads.com/@user/post/code) or just the code; an account is the username (without the @).

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Threads?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Is there a unified API for Pinterest pins/boards and Threads public posts?](https://feedmcp.com/answers/pinterest-and-threads-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/threads/](https://feedmcp.com/apis/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
