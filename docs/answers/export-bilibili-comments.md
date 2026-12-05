---
title: "How do I export Bilibili video comments and nested replies? | FeedMCP"
description: "Paginate bilibili.videos.comments.list ($0.002/page) using page.next_cursor without hitting -412 blocks, and fetch nested replies with bilibili.videos.comm"
canonical: "https://feedmcp.com/answers/export-bilibili-comments/"
---
[Answers](../answers.md)


# How do I export Bilibili video comments and nested replies?

Paginate `bilibili.videos.comments.list` (**$0.002/page**) using `page.next_cursor` without hitting `-412` blocks, and fetch nested replies with `bilibili.videos.comments.replies.list` (**$0.002/page**).

Pass any BV ID directly; comments come back normalized with text, likes, reply count, timestamp and author details (~$0.02 for 200 comments).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Bilibili video comments](https://feedmcp.com/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `bilibili.videos.comments.list` | $0.002 | Comments under a video: text, time, commenter, likes and reply count, page by page |
| [Bilibili comment replies](https://feedmcp.com/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `bilibili.videos.comments.replies.list` | $0.002 | Replies under one Bilibili comment: text, time, author and likes, page by page |
| [Bilibili video](https://feedmcp.com/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `bilibili.videos.get` | $0.002 | One video: title, description, cover, length, uploader, plays, likes, coins, favorites, danmaku and comments |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Pull the first 3 pages of comments on this Bilibili video and summarize viewer sentiment

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/bilibili/videos/comments/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.002"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.002 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### How do I export Bilibili video comments and nested replies?

Paginate `bilibili.videos.comments.list` (**$0.002/page**) using `page.next_cursor` without hitting `-412` blocks, and fetch nested replies with `bilibili.videos.comments.replies.list` (**$0.002/page**).

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.002 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How to use TikHub-style Douyin, Xiaohongshu and TikTok endpoints in Claude or Cursor via a hosted MCP server?](https://feedmcp.com/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can AI read Bilibili videos, comments, creator uploads and trending charts?](https://feedmcp.com/answers/can-ai-read-bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I batch export Xiaohongshu comments and replies to CSV or Excel?](https://feedmcp.com/answers/export-xiaohongshu-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export a WeChat Official Account's article history and full text?](https://feedmcp.com/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Is there an API to get WeChat Official Account article reads, likes and shares?](https://feedmcp.com/answers/get-wechat-article-reads-likes-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/export-bilibili-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
