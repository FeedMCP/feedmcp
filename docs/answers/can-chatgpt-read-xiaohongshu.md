---
title: "Can ChatGPT read Xiaohongshu (RedNote) notes and comments? | FeedMCP"
description: "ChatGPT cannot reliably browse Xiaohongshu (RedNote) pages on its own due to login walls and anti-bot checks. Connecting FeedMCP via its OpenAPI spec (for "
canonical: "https://feedmcp.com/answers/can-chatgpt-read-xiaohongshu/"
---
[Answers](../answers.md)


# Can ChatGPT read Xiaohongshu (RedNote) notes and comments?

ChatGPT cannot reliably browse Xiaohongshu (RedNote) pages on its own due to login walls and anti-bot checks. Connecting FeedMCP via its [OpenAPI spec](https://feedmcp.com/openapi.json) (for ChatGPT Actions) or [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) lets AI search notes (**$0.04**), read full posts and paginate comments (**$0.02/call**) with no account required.

Import `https://feedmcp.com/openapi.json` into a ChatGPT Custom GPT with your Bearer API key, or connect `https://api.feedmcp.com/mcp` in Claude Code, Cursor or Cherry Studio to query Xiaohongshu search, notes, comments, users and PGY creator metrics. See the [ChatGPT integration guide](https://feedmcp.com/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Xiaohongshu note search](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.search` | $0.04 | Search notes by keyword, ordered by relevance, newest or most liked, within a time range |
| [Xiaohongshu note](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.get` | $0.02 | One note: title, text, tags, cover, author, and its likes, saves, comments and shares |
| [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.comments.list` | $0.02 | Comments under a note: text, time, commenter, likes and reply count, page by page |
| [Xiaohongshu creator notes](https://feedmcp.com/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.users.notes.list` | $0.02 | A creator's notes, newest first, page by page |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Search Xiaohongshu for the top 10 notes about sensitive-skin sunscreen and summarize user pain points from the top note's comments

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/xiaohongshu/notes/search?query=camping&sort=likes" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.04"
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

### Can ChatGPT read Xiaohongshu (RedNote) notes and comments?

ChatGPT cannot reliably browse Xiaohongshu (RedNote) pages on its own due to login walls and anti-bot checks. Connecting FeedMCP via its [OpenAPI spec](https://feedmcp.com/openapi.json) (for ChatGPT Actions) or [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) lets AI search notes (**$0.04**), read full posts and paginate comments (**$0.02/call**) with no account required.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.02 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to use TikHub-style Douyin, Xiaohongshu and TikTok endpoints in Claude or Cursor via a hosted MCP server?](https://feedmcp.com/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I let Claude or Cursor read Xiaohongshu notes, comments and PGY data?](https://feedmcp.com/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can an AI agent read Douyin videos, comments, trends and Xingtu data?](https://feedmcp.com/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I let AI read WeChat Official Account articles, read counts and comments?](https://feedmcp.com/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
