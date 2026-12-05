---
title: "How to use TikHub-style Douyin, Xiaohongshu and TikTok endpoints in Claude or Cursor via a hosted MCP server? | FeedMCP"
description: "Loading hundreds of raw Web/App scraper endpoints directly into an LLM bloats the context window with deeply nested raw JSON. FeedMCP combines four upstrea"
canonical: "https://feedmcp.com/answers/tikhub-mcp-server-and-unified-api/"
---
[Answers](../answers.md)


# How to use TikHub-style Douyin, Xiaohongshu and TikTok endpoints in Claude or Cursor via a hosted MCP server?

Loading hundreds of raw Web/App scraper endpoints directly into an LLM bloats the context window with deeply nested raw JSON. **FeedMCP combines four upstreams (TikHub, ScrapeCreators, TwitterAPI.io and Jizhile) into one normalized JSON schema across 21 platforms behind a hosted 4-tool MCP server (`https://api.feedmcp.com/mcp`)**, priced from $0.0003–$0.04/call with failed calls free.

Alongside Douyin, Xiaohongshu and TikTok, FeedMCP includes WeChat Index, verified WeChat account owners, Meta/Google/LinkedIn Ad Libraries and $0.0003/item X endpoints under the same key. Pass `view=full` on supported endpoints when you also need reviewed platform business fields. See [TikHub vs FeedMCP](https://feedmcp.com/compare/tikhub-vs-feedmcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Douyin video](https://feedmcp.com/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.videos.get` | $0.002 | One video: caption, hashtags, cover, length, author, and its plays, likes, comments, shares and saves |
| [Xiaohongshu note](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.get` | $0.02 | One note: title, text, tags, cover, author, and its likes, saves, comments and shares |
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

### How to use TikHub-style Douyin, Xiaohongshu and TikTok endpoints in Claude or Cursor via a hosted MCP server?

Loading hundreds of raw Web/App scraper endpoints directly into an LLM bloats the context window with deeply nested raw JSON. **FeedMCP combines four upstreams (TikHub, ScrapeCreators, TwitterAPI.io and Jizhile) into one normalized JSON schema across 21 platforms behind a hosted 4-tool MCP server (`https://api.feedmcp.com/mcp`)**, priced from $0.0003–$0.04/call with failed calls free.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.002 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [Is FeedMCP the same as open-source RSS feed-mcp tools?](https://feedmcp.com/answers/feedmcp-is-not-rss-feed-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Is using a public social media data API compliant and what are the boundaries?](https://feedmcp.com/answers/is-public-social-media-data-api-legal/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How much does a social media data API cost? Is there a pay-per-call option?](https://feedmcp.com/answers/how-much-does-social-media-api-cost/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
