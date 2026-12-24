---
title: "WeChat Channels Data API (2026): Creator Videos, Comments & Live Replays | FeedMCP"
description: "Third-party WeChat Channels API (7 endpoints): creator video lists, keyword video search, video details & comments ($0.03), comment replies ($0.025) and live replay lists ($0.09) via REST and MCP. Failures free."
canonical: "https://feedmcp.com/apis/wechat_channels/"
---
[Data APIs](../apis.md) / WeChat Channels


# WeChat Channels data API

Call 7 public WeChat Channels endpoints over one unified REST API and hosted MCP server — covering posts, comments, accounts and search from **$0.025/call**, pay per call with no subscription and **$0.00 charged on failures**. No WeChat Channels account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 7 endpoints

### Posts (4)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [WeChat Channels account videos](https://feedmcp.com/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An account's videos, newest first, with likes, saves, forwards and comments, page by page | $0.03 |
| [WeChat Channels video](https://feedmcp.com/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One video: caption, cover, duration, author, likes, saves, forwards and comments | $0.03 |
| [WeChat Channels video search](https://feedmcp.com/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search WeChat Channels videos through WeChat Search: caption, author, time, length and cover, by latest or hottest, time posted and length, page by page | $0.03 ($0.11 on automatic fallback) |
| [WeChat Channels live replays](https://feedmcp.com/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A Channels account’s live replays: title, start time, length, cover, likes, comments, shares and saves, page by page | $0.09 |

### Comments (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [WeChat Channels video comments](https://feedmcp.com/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Comments under a video: text, time, commenter, region and likes, page by page | $0.03 |
| [WeChat Channels comment replies](https://feedmcp.com/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Replies under one WeChat Channels comment: text, time, author and likes, page by page | $0.025 |

### Accounts (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [WeChat Channels profile](https://feedmcp.com/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A Channels account: name, bio, avatar, region, verification and video count | $0.03 |

## A typical use and its bill

One page of comments under a WeChat Channels post (the platform decides how many, usually 10–40): $0.03 a page, billed per page.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [WeChat Channels MCP server guide](https://feedmcp.com/mcp/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What are people complaining about under this WeChat Channels post? Top 20 by likes."
- "How did this WeChat Channels account's last 10 posts do?"
- "Search WeChat Channels for camping gear and give me the 10 posts with the most engagement."

## Questions

### How much does the WeChat Channels API cost?

From $0.025 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a WeChat Channels account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

An account is the v2_…@finder ID; a video is the numeric object ID (id in an account's video list) or the id in video search results (export/…).

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read WeChat Channels?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Guide：WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays](https://feedmcp.com/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Is there an API or MCP server to read WeChat Channels videos, comments and live replays?](https://feedmcp.com/answers/can-ai-read-wechat-channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/wechat_channels/](https://feedmcp.com/apis/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
