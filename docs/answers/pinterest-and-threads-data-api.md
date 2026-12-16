---
title: "Is there a unified API for Pinterest pins/boards and Threads public posts? | FeedMCP"
description: "Yes. FeedMCP includes 3 Pinterest endpoints (pin search, pin details and board pins at $0.006/call) and 5 Threads endpoints (post search, post details,…"
canonical: "https://feedmcp.com/answers/pinterest-and-threads-data-api/"
---
[Answers](../answers.md)


# Is there a unified API for Pinterest pins/boards and Threads public posts?

Yes. FeedMCP includes **3 Pinterest endpoints** (pin search, pin details and board pins at **$0.006/call**) and **5 Threads endpoints** (post search, post details, replies and profiles at **$0.003/call**, user posts at **$0.006/call**) behind one API key.

Use Pinterest for home, fashion and design trend research alongside Threads for real-time consumer and tech conversations—all from one MCP server.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Pinterest search](https://feedmcp.com/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `pinterest.pins.search` | $0.006 | Search pins by keyword: title, description, image and pinner, page by page |
| [Pinterest board pins](https://feedmcp.com/apis/pinterest/boards/pins/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `pinterest.boards.pins.list` | $0.006 | A board's pins: title, description, image, pinner and saves, page by page |
| [Threads post search](https://feedmcp.com/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `threads.posts.search` | $0.006 | Search posts by keyword, with likes, replies, reposts and quotes |
| [Threads post replies](https://feedmcp.com/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `threads.posts.replies.list` | $0.006 | The first batch of replies under a post: text, time, author and likes |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Search Pinterest for "minimalist desk setup" pins and check recent Threads discussions on desk accessories

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/pinterest/pins/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.006"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.006 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### Is there a unified API for Pinterest pins/boards and Threads public posts?

Yes. FeedMCP includes **3 Pinterest endpoints** (pin search, pin details and board pins at **$0.006/call**) and **5 Threads endpoints** (post search, post details, replies and profiles at **$0.003/call**, user posts at **$0.006/call**) behind one API key.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.006 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How do I track competitor ads across Meta, Google, TikTok and LinkedIn with one API?](https://feedmcp.com/answers/track-competitor-ads-meta-google-tiktok-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can I use an API for TikTok Shop product research, store tracking and review mining?](https://feedmcp.com/answers/tiktok-shop-competitor-research-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Is there an API to read full X (Twitter) Articles programmatically?](https://feedmcp.com/answers/x-article-and-thread-reader-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can I monitor public Telegram channels via REST API without MTProto?](https://feedmcp.com/answers/telegram-public-channel-monitoring-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/pinterest-and-threads-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
