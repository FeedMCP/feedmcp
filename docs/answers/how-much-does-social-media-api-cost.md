---
title: "How much does a social media data API cost? Is there a pay-per-call option? | FeedMCP"
description: "FeedMCP uses pure pay-per-call pricing with no monthly subscription and balances that never expire. Endpoints start at $0.0005 (most global platforms plus…"
canonical: "https://feedmcp.com/answers/how-much-does-social-media-api-cost/"
---
[Answers](../answers.md)


# How much does a social media data API cost? Is there a pay-per-call option?

FeedMCP uses **pure pay-per-call pricing with no monthly subscription** and balances that never expire. Endpoints start at **$0.0005** (most global platforms plus Douyin, Weibo, Zhihu and Bilibili are **$0.003/call**; Xiaohongshu and WeChat are **$0.03/call**), and all failed, timed-out or not-found calls are free.

New accounts receive **$0.10 free trial credit** with no credit card required—enough for 33 calls to $0.003 endpoints or 3 calls to $0.03 endpoints. You can cap spend per API key and enforce a per-request ceiling via `X-Max-Price` so agents never overspend. See [Pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or `/prices.json`.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [X post quotes](https://feedmcp.com/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.posts.quotes.list` | $0.0005 per item ($0.0005–0.01 a call) | Posts that quote a post: text, author, time, views, likes, replies and reposts, about 20 a page, newest first |
| [TikTok video comments](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.videos.comments.list` | $0.003 | Comments under a video: text, time, commenter, likes and reply count, page by page |
| [Douyin video comments](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.videos.comments.list` | $0.003 | Comments under a video: text, time, commenter, likes and reply count, page by page |
| [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.comments.list` | $0.03 ($0.07 / $0.10 on automatic fallback) | Comments under a note: text, time, commenter, likes and reply count, page by page |
| [WeChat article full text](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat_mp.articles.get` | $0.03 ($0.05 / $0.06 / $0.08 on automatic fallback) | One WeChat article: title, account, author, publish time, cover, digest and body text |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Check the free catalog first and estimate the cost of fetching 100 TikTok comments and 20 Xiaohongshu comments

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/tiktok/videos/comments/list?id=7700200904678559006" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.003"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.0005 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### How much does a social media data API cost? Is there a pay-per-call option?

FeedMCP uses **pure pay-per-call pricing with no monthly subscription** and balances that never expire. Endpoints start at **$0.0005** (most global platforms plus Douyin, Weibo, Zhihu and Bilibili are **$0.003/call**; Xiaohongshu and WeChat are **$0.03/call**), and all failed, timed-out or not-found calls are free.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.0005 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [Is FeedMCP the same as open-source RSS feed-mcp tools?](https://feedmcp.com/answers/feedmcp-is-not-rss-feed-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Is using a public social media data API compliant and what are the boundaries?](https://feedmcp.com/answers/is-public-social-media-data-api-legal/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/how-much-does-social-media-api-cost/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
