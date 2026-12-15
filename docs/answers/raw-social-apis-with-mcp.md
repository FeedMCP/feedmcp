---
title: "How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs? | FeedMCP"
description: "Loading hundreds of raw Web/App scraper endpoints directly into an LLM bloats the context window with deeply nested raw JSON. FeedMCP combines multiple…"
canonical: "https://feedmcp.com/answers/raw-social-apis-with-mcp/"
---
[Answers](../answers.md)


# How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?

Loading hundreds of raw Web/App scraper endpoints directly into an LLM bloats the context window with deeply nested raw JSON. **FeedMCP combines multiple global and Chinese data sources into one normalized JSON schema across 21 platforms behind a hosted 4-tool MCP server (`https://api.feedmcp.com/mcp`)**, priced from $0.0003–$0.04/call with failed calls free.

Alongside Douyin, Xiaohongshu and TikTok, FeedMCP includes WeChat Index, verified WeChat account owners, Meta/Google/LinkedIn Ad Libraries and $0.0003/item X endpoints under the same key. Pass `view=full` on supported endpoints when you also need reviewed platform business fields. See [Raw social media APIs vs FeedMCP](https://feedmcp.com/compare/raw-social-apis-vs-feedmcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Douyin video](https://feedmcp.com/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.videos.get` | $0.002 | One video: caption, hashtags, cover, length, author, and its plays, likes, comments, shares and saves |
| [Xiaohongshu note](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.get` | $0.02 ($0.03 when the backup route serves it) | One note: title, text, tags, cover, author, and its likes, saves, comments and shares |
| [TikTok video](https://feedmcp.com/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.videos.get` | $0.002 | One video: caption, hashtags, cover, duration, author, and its views, likes, comments, shares and saves |
| [WeChat Index](https://feedmcp.com/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat.index.history` | $0.10 | A keyword’s WeChat Index for each of the last 30 days (WeChat’s score of attention across search, articles, Moments and more) |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Fetch this Douyin video and this TikTok video via FeedMCP and compare their normalized fields

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/douyin/videos/get?id=7372484719365098803" \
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

### How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?

Loading hundreds of raw Web/App scraper endpoints directly into an LLM bloats the context window with deeply nested raw JSON. **FeedMCP combines multiple global and Chinese data sources into one normalized JSON schema across 21 platforms behind a hosted 4-tool MCP server (`https://api.feedmcp.com/mcp`)**, priced from $0.0003–$0.04/call with failed calls free.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.002 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [MediaCrawler keeps breaking or requiring login—what is a reliable API alternative?](https://feedmcp.com/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [No API Key Needed: Connect ChatGPT or Claude to Xiaohongshu & Douyin via OAuth MCP (2026)](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Do Chanmama, Qiangua or Newrank have public APIs? What can developers & AI use instead?](https://feedmcp.com/answers/chanmama-qiangua-newrank-api-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
