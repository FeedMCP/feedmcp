---
title: "How do I batch export Xiaohongshu comments and replies to CSV or Excel? | FeedMCP"
description: "Call FeedMCP's xiaohongshu.notes.comments.list ($0.02/page) and follow page.next_cursor in a short Python loop to export all public comments to CSV/Excel. "
canonical: "https://feedmcp.com/answers/export-xiaohongshu-comments-csv/"
---
[Answers](../answers.md)


# How do I batch export Xiaohongshu comments and replies to CSV or Excel?

Call FeedMCP's `xiaohongshu.notes.comments.list` (**$0.02/page**) and follow `page.next_cursor` in a short Python loop to export all public comments to CSV/Excel. For nested replies, call `xiaohongshu.notes.comments.replies.list` (**$0.02/page**). Failures are never charged.

Each page returns ~10–20 top-level comments (~$0.10–$0.20 per 100 comments), already normalized with `id`, `text`, `likes`, `reply_count`, `created_at` and `author.name`. See the full script in our [Xiaohongshu Python guide](https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.comments.list` | $0.02 | Comments under a note: text, time, commenter, likes and reply count, page by page |
| [Xiaohongshu comment replies](https://feedmcp.com/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.comments.replies.list` | $0.02 | Replies under one Xiaohongshu comment: text, time, author and likes, page by page |
| [Xiaohongshu note](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.get` | $0.02 ($0.03 when the backup route serves it) | One note: title, text, tags, cover, author, and its likes, saves, comments and shares |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Fetch the first 3 pages of comments on this Xiaohongshu note and format them as a CSV table

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/xiaohongshu/notes/comments/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.02"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.02 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### How do I batch export Xiaohongshu comments and replies to CSV or Excel?

Call FeedMCP's `xiaohongshu.notes.comments.list` (**$0.02/page**) and follow `page.next_cursor` in a short Python loop to export all public comments to CSV/Excel. For nested replies, call `xiaohongshu.notes.comments.replies.list` (**$0.02/page**). Failures are never charged.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.02 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [No API Key Needed: Connect ChatGPT or Claude to Xiaohongshu & Douyin via OAuth MCP (2026)](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Can ChatGPT read Xiaohongshu (RedNote) notes and comments? (OAuth MCP, no API key)](https://feedmcp.com/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/export-xiaohongshu-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
