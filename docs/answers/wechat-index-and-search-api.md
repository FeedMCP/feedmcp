---
title: "How do I query WeChat Index, WeChat Search suggestions and account owners via API? | FeedMCP"
description: "FeedMCP exposes WeChat ecosystem intelligence endpoints: wechat.index.history (WeChat Index trends, $0.22), wechat.keywords.related (WeChat Search…"
canonical: "https://feedmcp.com/answers/wechat-index-and-search-api/"
---
[Answers](../answers.md)


# How do I query WeChat Index, WeChat Search suggestions and account owners via API?

FeedMCP exposes WeChat ecosystem intelligence endpoints: `wechat.index.history` (WeChat Index trends, **$0.22**), `wechat.keywords.related` (WeChat Search suggestions, **$0.22**), `wechat.accounts.search` (Official Accounts, Channels & Mini Programs, **$0.03**) and `wechat_mp.accounts.owner.get` (verified entity owner, **$0.22**).

Ideal for brand demand tracking, WeChat Search keyword discovery and identifying corporate entities behind Official Accounts. See [WeChat Search](https://feedmcp.com/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) and [WeChat MP](https://feedmcp.com/apis/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [WeChat Index](https://feedmcp.com/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat.index.history` | $0.22 | A keyword’s WeChat Index for each of the last 30 days (WeChat’s score of attention across search, articles, Moments and more) |
| [WeChat Search suggestions](https://feedmcp.com/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat.keywords.related` | $0.22 | The suggestions WeChat Search lists as a keyword is typed, about 10, in the order shown |
| [WeChat account search](https://feedmcp.com/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat.accounts.search` | $0.03 ($0.05 on automatic fallback) | Find WeChat Official Accounts, service accounts, Channels accounts and mini programs by keyword through WeChat Search: ID, WeChat ID, name, bio, avatar, verified owner and type, optionally one type only |
| [WeChat account owner](https://feedmcp.com/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat_mp.accounts.owner.get` | $0.22 | Who a WeChat Official Account is registered to: company, owner type, country, verification status and date, registration date and authorised third-party services |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Fetch WeChat Search suggestions for this keyword and check the verified corporate owner of this Official Account

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/wechat/index/history" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.22"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.03 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### How do I query WeChat Index, WeChat Search suggestions and account owners via API?

FeedMCP exposes WeChat ecosystem intelligence endpoints: `wechat.index.history` (WeChat Index trends, **$0.22**), `wechat.keywords.related` (WeChat Search suggestions, **$0.22**), `wechat.accounts.search` (Official Accounts, Channels & Mini Programs, **$0.03**) and `wechat_mp.accounts.owner.get` (verified entity owner, **$0.22**).

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.03 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How do I let ChatGPT, Claude or other AI read WeChat Official Account articles, read counts and comments?](https://feedmcp.com/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export a WeChat Official Account's article history and full text?](https://feedmcp.com/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [wewe-rss / we-mp-rss keeps breaking—what is a stable WeChat Official Account API alternative?](https://feedmcp.com/answers/wewe-rss-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Do Chanmama, Qiangua or Newrank have public APIs? What can developers & AI use instead?](https://feedmcp.com/answers/chanmama-qiangua-newrank-api-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/wechat-index-and-search-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
