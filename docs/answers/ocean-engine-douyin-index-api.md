---
title: "How can I query Douyin Ocean Engine (Juliang Suanshu) keyword index & audience data via API? | FeedMCP"
description: "FeedMCP provides 8 Ocean Engine index endpoints: daily keyword trend history ($0.006/call), plus related keywords, keyword audience demographics (with…"
canonical: "https://feedmcp.com/answers/ocean-engine-douyin-index-api/"
---
[Answers](../answers.md)


# How can I query Douyin Ocean Engine (Juliang Suanshu) keyword index & audience data via API?

FeedMCP provides **8 Ocean Engine index endpoints**: daily keyword trend history (**$0.006/call**), plus related keywords, keyword audience demographics (with TGI), live topics, high-index videos and creator index metrics at **$0.002/call** each.

Useful for seasonal demand forecasting, product trend validation and TGI audience targeting—returned as normalized series and breakdown objects.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Douyin keyword index](https://feedmcp.com/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.index.keywords.history` | $0.006 | Daily composite and search index of 1–5 keywords on Douyin, the last 30 days by default, optionally by province. Only keywords Douyin Index tracks have data; rare long-tail words have none |
| [Douyin related keywords](https://feedmcp.com/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.index.keywords.related` | $0.002 | The words most related to a keyword on Douyin for a week: rank, search index and change in relevance. Only keywords Douyin Index tracks have data; rare long-tail words have none |
| [Douyin keyword audience](https://feedmcp.com/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.index.keywords.audience.get` | $0.002 | Who searches and watches a keyword on Douyin: age, gender, province, city, city tier and interests, with share and TGI |
| [Douyin live topics](https://feedmcp.com/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.index.trends.list` | $0.002 | Ocean Engine’s live topic board or fastest-rising board, about 30 entries: topic, heat index and category |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Check the 30-day Ocean Engine keyword trend, related words and audience TGI for hiking jackets

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/douyin/index/keywords/history" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.006"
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

### How can I query Douyin Ocean Engine (Juliang Suanshu) keyword index & audience data via API?

FeedMCP provides **8 Ocean Engine index endpoints**: daily keyword trend history (**$0.006/call**), plus related keywords, keyword audience demographics (with TGI), live topics, high-index videos and creator index metrics at **$0.002/call** each.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.002 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [What is Douyin Xingtu data, and is there an API for creator rates and audience profiles?](https://feedmcp.com/answers/what-is-douyin-xingtu-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Do Chanmama, Qiangua or Newrank have public APIs? What can developers & AI use instead?](https://feedmcp.com/answers/chanmama-qiangua-newrank-api-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/ocean-engine-douyin-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
