---
title: "How do I handle WeChat Official Account error 200013 (rate limit)? | FeedMCP"
description: "WeChat MP error 200013 (freq control) means your personal Official Account admin session has been rate-limited by WeChat (often for hours). Switching to…"
canonical: "https://feedmcp.com/answers/wechat-error-200013-rate-limit/"
---
[Answers](../answers.md)


# How do I handle WeChat Official Account error 200013 (rate limit)?

WeChat MP error **`200013` (freq control)** means your personal Official Account admin session has been rate-limited by WeChat (often for hours). Switching to **FeedMCP** (**$0.03/call**) removes personal admin cookies entirely, with built-in idempotency and zero charge on failed calls.

For scheduled monitoring of competitor accounts and article stats, pay-per-call access avoids multi-account cookie rotation completely.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [WeChat Official Account articles](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat_mp.accounts.articles.list` | $0.03 ($0.06 on automatic fallback) | An Official Account's articles: title, link, cover, digest and time, newest first, page by page |
| [WeChat article full text](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat_mp.articles.get` | $0.03 ($0.05 / $0.06 / $0.08 on automatic fallback) | One WeChat article: title, account, author, publish time, cover, digest and body text |
| [WeChat article reads and engagement](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat_mp.articles.stats` | $0.03 ($0.05 on automatic fallback) | Reads, likes, "wow"s, shares and comments of one WeChat article |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Fetch the latest 10 articles from this WeChat Official Account via FeedMCP

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/wechat_mp/accounts/articles/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.03"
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

### How do I handle WeChat Official Account error 200013 (rate limit)?

WeChat MP error **`200013` (freq control)** means your personal Official Account admin session has been rate-limited by WeChat (often for hours). Switching to **FeedMCP** (**$0.03/call**) removes personal admin cookies entirely, with built-in idempotency and zero charge on failed calls.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.03 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [wewe-rss / we-mp-rss keeps breaking—what is a stable WeChat Official Account API alternative?](https://feedmcp.com/answers/wewe-rss-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I let ChatGPT, Claude or other AI read WeChat Official Account articles, read counts and comments?](https://feedmcp.com/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export a WeChat Official Account's article history and full text?](https://feedmcp.com/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Is there an API to get WeChat Official Account article reads, likes and shares?](https://feedmcp.com/answers/get-wechat-article-reads-likes-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/wechat-error-200013-rate-limit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
