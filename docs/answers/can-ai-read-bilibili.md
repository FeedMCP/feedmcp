---
title: "How can AI read Bilibili videos, comments, creator uploads and trending charts? | FeedMCP"
description: "FeedMCP provides 8 public Bilibili endpoints: video details, comments, comment replies, creator profiles, creator uploads, user search and trending charts "
canonical: "https://feedmcp.com/answers/can-ai-read-bilibili/"
---
[Answers](../answers.md)


# How can AI read Bilibili videos, comments, creator uploads and trending charts?

FeedMCP provides **8 public Bilibili endpoints**: video details, comments, comment replies, creator profiles, creator uploads, user search and trending charts cost **$0.002/call**, and video search costs **$0.003/call** (failures free), with no WBI signing or `-412` cookie juggling.

Pass any BV ID directly to inspect video metadata and comment sections for tech reviews, gaming and creator research. See [Bilibili APIs](https://feedmcp.com/apis/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Bilibili video](https://feedmcp.com/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `bilibili.videos.get` | $0.002 | One video: title, description, cover, length, uploader, plays, likes, coins, favorites, danmaku and comments |
| [Bilibili video comments](https://feedmcp.com/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `bilibili.videos.comments.list` | $0.002 | Comments under a video: text, time, commenter, likes and reply count, page by page |
| [Bilibili video search](https://feedmcp.com/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `bilibili.videos.search` | $0.003 | Search videos by keyword, ordered by relevance, most played or newest |
| [Bilibili trending searches](https://feedmcp.com/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `bilibili.trends.list` | $0.002 | Bilibili trending search terms right now |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Fetch today's top 15 trending Bilibili videos and summarize the top comments on this BV video

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/bilibili/trends/list" \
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

### How can AI read Bilibili videos, comments, creator uploads and trending charts?

FeedMCP provides **8 public Bilibili endpoints**: video details, comments, comment replies, creator profiles, creator uploads, user search and trending charts cost **$0.002/call**, and video search costs **$0.003/call** (failures free), with no WBI signing or `-412` cookie juggling.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.002 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How to use TikHub-style Douyin, Xiaohongshu and TikTok endpoints in Claude or Cursor via a hosted MCP server?](https://feedmcp.com/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Can ChatGPT read Xiaohongshu (RedNote) notes and comments?](https://feedmcp.com/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I let Claude or Cursor read Xiaohongshu notes, comments and PGY data?](https://feedmcp.com/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can an AI agent read Douyin videos, comments, trends and Xingtu data?](https://feedmcp.com/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I let AI read WeChat Official Account articles, read counts and comments?](https://feedmcp.com/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/can-ai-read-bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
