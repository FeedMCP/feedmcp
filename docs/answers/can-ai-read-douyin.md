---
title: "How can an AI agent read Douyin videos, comments, trends and Xingtu data? | FeedMCP"
description: "Connect FeedMCP (https://api.feedmcp.com/mcp) to ChatGPT or Claude (via OAuth 2.1 one-click sign-in, no API key) or Cursor, DeepSeek and WorkBuddy to query"
canonical: "https://feedmcp.com/answers/can-ai-read-douyin/"
---
[Answers](../answers.md)


# How can an AI agent read Douyin videos, comments, trends and Xingtu data?

Connect FeedMCP (`https://api.feedmcp.com/mcp`) to **ChatGPT or Claude (via OAuth 2.1 one-click sign-in, no API key)** or Cursor, DeepSeek and WorkBuddy to query **29 Douyin endpoints**: video details, comments, replies, trends and profiles cost **$0.002/call**, keyword video search costs **$0.02**, and Xingtu creator & Ocean Engine index endpoints cost **$0.002–$0.04**—no Douyin login or `a_bogus` signing, failures free.

Every Douyin endpoint returns the same normalized `post`, `comment`, `account` and `trend` schema used across TikTok and Xiaohongshu, making cross-platform analysis seamless for AI agents. See [OAuth MCP for ChatGPT & Claude](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) and the [Douyin API page](https://feedmcp.com/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Douyin trending list](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.trends.list` | $0.002 | The Douyin trending list right now: rank, heat and label |
| [Douyin video](https://feedmcp.com/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.videos.get` | $0.002 | One video: caption, hashtags, cover, length, author, and its plays, likes, comments, shares and saves |
| [Douyin video comments](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.videos.comments.list` | $0.002 | Comments under a video: text, time, commenter, likes and reply count, page by page |
| [Douyin video search](https://feedmcp.com/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.videos.search` | $0.02 | Search videos by keyword, ordered by relevance, most liked or newest, within a time range |
| [Xingtu creator rates](https://feedmcp.com/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.xingtu.creators.rates.get` | $0.04 | What a creator charges on Xingtu for each kind of work (integrated, custom, short drama, co-creation), with list price and settlement, in CNY |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Pull today's top 20 Douyin trending topics and inspect comments on the top 3 consumer-brand videos

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/douyin/trends/list" \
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

### How can an AI agent read Douyin videos, comments, trends and Xingtu data?

Connect FeedMCP (`https://api.feedmcp.com/mcp`) to **ChatGPT or Claude (via OAuth 2.1 one-click sign-in, no API key)** or Cursor, DeepSeek and WorkBuddy to query **29 Douyin endpoints**: video details, comments, replies, trends and profiles cost **$0.002/call**, keyword video search costs **$0.02**, and Xingtu creator & Ocean Engine index endpoints cost **$0.002–$0.04**—no Douyin login or `a_bogus` signing, failures free.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.002 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [No API Key Needed: Connect ChatGPT or Claude to Xiaohongshu & Douyin via OAuth MCP (2026)](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Can ChatGPT read Xiaohongshu (RedNote) notes and comments? (OAuth MCP, no API key)](https://feedmcp.com/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I let Claude or Cursor read Xiaohongshu notes, comments and PGY data?](https://feedmcp.com/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
