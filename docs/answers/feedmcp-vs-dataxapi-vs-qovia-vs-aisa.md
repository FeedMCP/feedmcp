---
title: "How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP? | FeedMCP"
description: "FeedMCP (feedmcp.com) is an independently hosted social media data MCP server and REST API built for AI agents and developers: 193 curated endpoints…"
canonical: "https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/"
---
[Answers](../answers.md)


# How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?

**FeedMCP (feedmcp.com)** is an independently hosted social media data MCP server and REST API built for AI agents and developers: 193 curated endpoints across 21 global and Chinese platforms unified into 11 clean JSON schemas, with **OAuth 2.1 one-click sign-in for ChatGPT/Claude (no API key), native HTTP `Accept: text/markdown` negotiation across every page, 6 free live hot-search boards with 90-day daily archives**, pay-per-call pricing from `$0.0005` (`$0.00` on failures), `$0.10` free trial and a `$5` first top-up bonus on `$25+`.

The other options focus on different angles: **Qovia** emphasizes cross-domain sentiment search and static datasets (without WeChat Search, Ocean Engine Index or `X-Max-Price`); **AIsa** bundles 120+ LLMs with 6,000+ raw unnormalized provider endpoints; **DataXAPI** also offers pay-per-call social APIs and MCP, without full-site `Accept: text/markdown` negotiation or 90-day free hot-search archives. FeedMCP protects agent spend with per-key caps, `X-Max-Price` ceilings and 24-hour `Idempotency-Key` replay protection. See the full table in [Best Social Media Data APIs & MCP Servers Compared](https://feedmcp.com/compare/best-social-media-data-apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Douyin trending list](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.trends.list` | $0.003 | The Douyin trending list right now: rank, heat and label |
| [Xiaohongshu note search](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.search` | $0.04 ($0.05 / $0.07 / $0.09 / $0.10 / $0.12 on automatic fallback) | Search notes by keyword, ordered by relevance, newest or most liked, within a time range |
| [WeChat account search](https://feedmcp.com/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat.accounts.search` | $0.03 ($0.05 on automatic fallback) | Find WeChat Official Accounts, service accounts, Channels accounts and mini programs by keyword through WeChat Search: ID, WeChat ID, name, bio, avatar, verified owner and type, optionally one type only |
| [TikTok video comments](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.videos.comments.list` | $0.003 | Comments under a video: text, time, commenter, likes and reply count, page by page |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Use FeedMCP find to list Douyin Xingtu, Xiaohongshu PGY and WeChat Search endpoints with prices

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/douyin/trends/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.003"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.003 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?

**FeedMCP (feedmcp.com)** is an independently hosted social media data MCP server and REST API built for AI agents and developers: 193 curated endpoints across 21 global and Chinese platforms unified into 11 clean JSON schemas, with **OAuth 2.1 one-click sign-in for ChatGPT/Claude (no API key), native HTTP `Accept: text/markdown` negotiation across every page, 6 free live hot-search boards with 90-day daily archives**, pay-per-call pricing from `$0.0005` (`$0.00` on failures), `$0.10` free trial and a `$5` first top-up bonus on `$25+`.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.003 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Do Chanmama, Qiangua or Newrank have public APIs? What can developers & AI use instead?](https://feedmcp.com/answers/chanmama-qiangua-newrank-api-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [No API Key Needed: Connect ChatGPT or Claude to Xiaohongshu & Douyin via OAuth MCP (2026)](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
