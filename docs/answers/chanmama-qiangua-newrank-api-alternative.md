---
title: "Do Chanmama, Qiangua or Newrank have public APIs? What can developers & AI use instead? | FeedMCP"
description: "Platforms like Chanmama, Qiangua and Newrank are built primarily as web dashboards, with API access typically gated behind expensive annual enterprise…"
canonical: "https://feedmcp.com/answers/chanmama-qiangua-newrank-api-alternative/"
---
[Answers](../answers.md)


# Do Chanmama, Qiangua or Newrank have public APIs? What can developers & AI use instead?

Platforms like Chanmama, Qiangua and Newrank are built primarily as web dashboards, with API access typically gated behind expensive annual enterprise contracts. For developers and AI agents needing on-demand Douyin Xingtu, Xiaohongshu PGY and WeChat MP data, **FeedMCP offers self-serve pay-per-call REST APIs and MCP ($0.003–$0.04/call)** with no annual commitment.

Pay only for the exact creators, posts and keywords you query—turning enterprise SaaS overhead into usage-based spend. See our [Xiaohongshu](https://feedmcp.com/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) and [WeChat MP](https://feedmcp.com/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) comparisons.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Xingtu creator performance](https://feedmcp.com/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.xingtu.creators.metrics` | $0.006 ($0.15 on automatic fallback) | A creator's recent videos: median views, average likes, comments and shares, interaction and completion rates, average watch time, expected CPM and CPE |
| [PGY blogger overview](https://feedmcp.com/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.pgy.creators.metrics` | $0.06 | PGY’s core figures for a blogger: impression, read and engagement medians, expected CPM, CPE and cost per read for pictures and videos, 30-day follower growth and response rate |
| [WeChat article reads and engagement](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat_mp.articles.stats` | $0.03 ($0.05 on automatic fallback) | Reads, likes, "wow"s, shares and comments of one WeChat article |
| [Douyin keyword index](https://feedmcp.com/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.index.keywords.history` | $0.01 | Daily composite and search index of 1–5 keywords on Douyin, the last 30 days by default, optionally by province. Only keywords Douyin Index tracks have data; rare long-tail words have none |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Compare this Douyin creator's Xingtu metrics and this Xiaohongshu creator's PGY metrics in one evaluation table

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/douyin/xingtu/creators/metrics" \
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

### Do Chanmama, Qiangua or Newrank have public APIs? What can developers & AI use instead?

Platforms like Chanmama, Qiangua and Newrank are built primarily as web dashboards, with API access typically gated behind expensive annual enterprise contracts. For developers and AI agents needing on-demand Douyin Xingtu, Xiaohongshu PGY and WeChat MP data, **FeedMCP offers self-serve pay-per-call REST APIs and MCP ($0.003–$0.04/call)** with no annual commitment.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.006 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [No API Key Needed: Connect ChatGPT or Claude to Xiaohongshu & Douyin via OAuth MCP (2026)](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [MediaCrawler keeps breaking or requiring login—what is a reliable API alternative?](https://feedmcp.com/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/chanmama-qiangua-newrank-api-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
