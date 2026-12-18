---
title: "WeChat Search API: 3 endpoints, pay per call | FeedMCP"
description: "WeChat Search data API: accounts, search and trending, from $0.03 a call."
canonical: "https://feedmcp.com/apis/wechat/"
---
[Data APIs](../apis.md) / WeChat Search


# WeChat Search data API

Call 3 public WeChat Search endpoints over one unified REST API and hosted MCP server — covering accounts, search and trending from **$0.03/call**, pay per call with no subscription and **$0.00 charged on failures**. No WeChat Search account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 3 endpoints

### Accounts (1)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [WeChat account search](https://feedmcp.com/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Find WeChat Official Accounts, service accounts, Channels accounts and mini programs by keyword through WeChat Search: ID, WeChat ID, name, bio, avatar, verified owner and type, optionally one type only | $0.03 ($0.05 on automatic fallback) |

### Index and suggestions (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [WeChat Index](https://feedmcp.com/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A keyword’s WeChat Index for each of the last 30 days (WeChat’s score of attention across search, articles, Moments and more) | $0.22 |
| [WeChat Search suggestions](https://feedmcp.com/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | The suggestions WeChat Search lists as a keyword is typed, about 10, in the order shown | $0.22 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [WeChat Search MCP server guide](https://feedmcp.com/mcp/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Put the numbers for this WeChat Search post in a table."
- "How did this WeChat Search account's last 10 posts do?"
- "What is trending on WeChat Search right now?"

## Questions

### How much does the WeChat Search API cost?

From $0.03 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a WeChat Search account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

Just pass a keyword. Official accounts come back with their gh_… ID, Channels accounts with v2_…@finder, mini programs with their gh_… ID.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read WeChat Search?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Official API Pricing：Is the WeChat Official Account API Free? (2026) ¥300 Verification, Quotas & Read-Count Limits](https://feedmcp.com/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Compare：WeChat Official Account API comparison: Official MP vs wewe-rss vs SaaS vs FeedMCP](https://feedmcp.com/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays](https://feedmcp.com/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I let ChatGPT, Claude or other AI read WeChat Official Account articles, read counts and comments?](https://feedmcp.com/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export a WeChat Official Account's article history and full text?](https://feedmcp.com/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [wewe-rss / we-mp-rss keeps breaking—what is a stable WeChat Official Account API alternative?](https://feedmcp.com/answers/wewe-rss-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I query WeChat Index, WeChat Search suggestions and account owners via API?](https://feedmcp.com/answers/wechat-index-and-search-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/wechat/](https://feedmcp.com/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
