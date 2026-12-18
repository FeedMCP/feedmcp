---
title: "WeChat Official Accounts API (2026): Article Search, Full Text, Reads & Comments | FeedMCP"
description: "Third-party WeChat Official Accounts API (8 endpoints from $0.03/call, no WeChat login): keyword article search, full text, reads/likes/shares stats, paginated comments & replies, account history and owner info. Failures free."
canonical: "https://feedmcp.com/apis/wechat_mp/"
---
[Data APIs](../apis.md) / WeChat Official Accounts


# WeChat Official Accounts data API

Call 8 public WeChat Official Accounts endpoints over one unified REST API and hosted MCP server — covering posts, comments, accounts and search from **$0.03/call**, pay per call with no subscription and **$0.00 charged on failures**. No WeChat Official Accounts account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 8 endpoints

### Posts (4)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [WeChat article full text](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One WeChat article: title, account, author, publish time, cover, digest and body text | $0.03 ($0.05 / $0.06 / $0.08 on automatic fallback) |
| [WeChat article reads and engagement](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Reads, likes, "wow"s, shares and comments of one WeChat article | $0.03 ($0.05 on automatic fallback) |
| [WeChat Official Account articles](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An Official Account's articles: title, link, cover, digest and time, newest first, page by page | $0.03 ($0.06 on automatic fallback) |
| [WeChat article search](https://feedmcp.com/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search WeChat Official Account articles through WeChat Search: title, summary, account, time, cover and link, by latest or hottest and time posted, page by page | $0.03 ($0.05 / $0.11 on automatic fallback) |

### Comments (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [WeChat article comments](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Featured comments under a WeChat article: text, time, commenter and likes | $0.03 |
| [WeChat article comment replies](https://feedmcp.com/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Replies under one comment on a WeChat article, including the author’s: text, time and author | $0.03 |

### Accounts (2)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [WeChat Official Account profile](https://feedmcp.com/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | An Official Account: name, description, avatar and verified owner | $0.03 |
| [WeChat account owner](https://feedmcp.com/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Who a WeChat Official Account is registered to: company, owner type, country, verification status and date, registration date and authorised third-party services | $0.22 |

## A typical use and its bill

One page of comments under a WeChat Official Accounts post (the platform decides how many, usually 10–40): $0.03 a page, billed per page.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [WeChat Official Accounts MCP server guide](https://feedmcp.com/mcp/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "What are people complaining about under this WeChat Official Accounts post? Top 20 by likes."
- "How did this WeChat Official Accounts account's last 10 posts do?"
- "Search WeChat Official Accounts for camping gear and give me the 10 posts with the most engagement."

## Questions

### How much does the WeChat Official Accounts API cost?

From $0.03 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a WeChat Official Accounts account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

Articles take an mp.weixin.qq.com link; accounts take the gh_… ID or the WeChat ID.

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read WeChat Official Accounts?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Official API Pricing：Is the WeChat Official Account API Free? (2026) ¥300 Verification, Quotas & Read-Count Limits](https://feedmcp.com/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Compare：WeChat Official Account API comparison: Official MP vs wewe-rss vs SaaS vs FeedMCP](https://feedmcp.com/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I let ChatGPT, Claude or other AI read WeChat Official Account articles, read counts and comments?](https://feedmcp.com/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export a WeChat Official Account's article history and full text?](https://feedmcp.com/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Is there an API to get WeChat Official Account article reads, likes and shares?](https://feedmcp.com/answers/get-wechat-article-reads-likes-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [wewe-rss / we-mp-rss keeps breaking—what is a stable WeChat Official Account API alternative?](https://feedmcp.com/answers/wewe-rss-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/wechat_mp/](https://feedmcp.com/apis/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
