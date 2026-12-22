---
title: "Is the WeChat Official Account API Free? (2026) ¥300 Verification, Quotas & Read-Count Limits | FeedMCP"
description: "WeChat's official MP API charges $0 per call (¥300/year corporate verification), but only manages your own account and cannot read external articles, read counts or comments. Compare with FeedMCP at $0.03/call."
canonical: "https://feedmcp.com/official-api-pricing/wechat/"
---
[Official API Pricing](../official-api-pricing.md) / WeChat Official Accounts


# Is the WeChat Official Account API Free? (2026) ¥300 Verification, Quotas & Read-Count Limits

**WeChat's official Official Account (MP) API charges $0 per call (businesses pay ¥300/year for WeChat Verification to unlock advanced endpoints), but it is strictly limited to managing your own account**: it **cannot** search external Official Accounts, fetch other accounts' article histories, read their view/like/share counts or comments, or query WeChat Index, and daily calls are capped (returning error `45009` when exceeded). With **FeedMCP**, you can read public WeChat MP article full text, read/like/share stats, comments, account profiles, article history and WeChat article search at **$0.03/call** (verified business owner and WeChat Index at **$0.22/call**) with no WeChat login or QR scan—$0.10 free trial credit and failed calls free.

Verified 2026-12-22 · Live FeedMCP prices synced from [prices.json](https://feedmcp.com/prices.json)

## What does the official WeChat Official Accounts API cost? Quotas & access rules

WeChat's Official Account platform provides rich server APIs for publishing and messaging, strictly bounded to accounts you own:

| Official capability / item | Official cost | Quota / rate limits | Hard boundaries |
| --- | --- | --- | --- |
| WeChat Verification (required for advanced APIs) | **¥300 / year** (businesses & sole proprietors) | Annual renewal required | Unverified personal accounts cannot unlock most server APIs |
| Drafts & Free Publish (`freepublish/submit`) | $0 (Free) | Daily quotas (e.g., ~1,000 drafts/day, ~100 publishes/day; `45009` on overflow) | **Publishing to your own Official Account only** |
| DataCube analytics | $0 (Free) | Daily API call caps | **Your own account analytics only**; zero visibility into external publications |
| External articles, read counts, comments & WeChat Index | **Not offered officially** | N/A | Official APIs provide zero access to other accounts' articles, read/like counts or WeChat Search |

## When the official API is enough

- You are automating menus, customer-service replies, template messages or CMS draft publishing for your own verified Official Account.
- You only need private DataCube analytics for publications you own.

## Where the official API runs out or blocks you

- **Cannot read external `mp.weixin.qq.com` links or read counts:** Feeding a competitor's WeChat article to an AI agent or research pipeline is impossible via the official MP API, and DIY scrapers hit `200013` rate limits without read/like numbers.
- **No external article histories or featured comments:** Tracking competitor publishing cadence, reader comments and engagement requires dedicated public data endpoints.
- **No WeChat Search, verified owner lookup or WeChat Index API:** Keyword search across public WeChat articles, company owner verification and WeChat Index keyword trends are not exposed in the official developer portal.

## What the same jobs cost with FeedMCP

FeedMCP provides 8 WeChat Official Account endpoints + 3 WeChat Search & Index endpoints with zero WeChat login required and free failed calls:

| Job | Endpoint | Price | Estimated cost | Failure & empty rule |
| --- | --- | --- | --- | --- |
| Extract full WeChat article text & metadata by URL | [`wechat_mp.articles.get`](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.03 ($0.05 / $0.06 / $0.08 on automatic fallback)** | 1,000 base calls $30.00 | Failures, timeouts & 404 free |
| Fetch article reads, likes, shares & comment counts | [`wechat_mp.articles.stats`](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.03 ($0.05 on automatic fallback)** | 1,000 base calls $30.00 | Failures, timeouts & 404 free |
| List a WeChat Official Account's historical articles | [`wechat_mp.accounts.articles.list`](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.03 ($0.06 on automatic fallback)** | 1,000 base calls $30.00 | Failures, timeouts & 404 free |
| Fetch featured reader comments on an article | [`wechat_mp.articles.comments.list`](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.03** | 1,000 base calls $30.00 | Failures, timeouts & 404 free |
| Search public WeChat articles by keyword | [`wechat_mp.articles.search`](https://feedmcp.com/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.03 ($0.05 / $0.11 on automatic fallback)** | 1,000 base calls $30.00 | Failures free; empty search billed |
| Look up verified corporate owner of an account | [`wechat_mp.accounts.owner.get`](https://feedmcp.com/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.22** | 1,000 base calls $220.00 | Failures, timeouts & 404 free |
| Query historical WeChat Index trend for a keyword | [`wechat.index.history`](https://feedmcp.com/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.22** | 1,000 base calls $220.00 | Failures free; empty search billed |

## Call it in 3 lines or from your AI (MCP)

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) for **$0.10 free trial credit** (no card), or connect the hosted MCP server `https://api.feedmcp.com/mcp` directly to ChatGPT, Claude, Cursor or Codex (OAuth 2.1 supported). Every call supports `X-Max-Price`, 24-hour `Idempotency-Key` deduplication and per-key spend caps.

### cURL

```bash
curl "https://api.feedmcp.com/v1/wechat_mp/articles/search?keyword=%E9%9C%B2%E8%90%A5" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.03"
```

### Ask your AI over MCP

> Search WeChat Official Account articles about AI Agents from the past week, then fetch full text and read/like counts for the top 3

## Why teams pick FeedMCP

- **Zero charge on failures, timeouts or 404s**: unlike providers that still bill when an upstream platform fails or times out, FeedMCP marks every response with `charged` and bills only on success.
- **No monthly floor & non-expiring credit**: pay per call with $0.10 free trial credit (no card, no enterprise contract).
- **One normalized JSON schema across 21 platforms**: cut LLM token overhead and reuse one parser across global & Chinese platforms.
- **Built-in spend guardrails**: per-key spend caps, `X-Max-Price` per-call ceilings and 24-hour `Idempotency-Key` replay.

## Frequently asked questions

### Is the official WeChat Official Account API free?

API calls themselves cost $0, though businesses pay ¥300/year for WeChat Verification to unlock advanced features. However, official APIs strictly work on accounts you own—never external publications.

### Can the official WeChat API read other accounts' articles or view counts?

No. WeChat restricts DataCube and account APIs to your own verified account. FeedMCP provides login-free public article text, read/like/share counts, comments and history lists at $0.03/call.

### How does FeedMCP compare to self-hosted tools like wewe-rss?

Self-hosted RSS tools depend on personal login sessions that expire or hit `200013` rate limits and cannot retrieve read/like counts or comments. FeedMCP needs no WeChat login, includes read/like stats and comments, and connects directly over MCP.

### Are deleted WeChat articles or failed calls charged on FeedMCP?

Never. Deleted articles, bad URLs and timeouts return `charged: false`.

## Official sources

Official WeChat Official Accounts pricing and quota details verified on 2026-12-22 from:

- [WeChat Official Account Developer Docs](https://developers.weixin.qq.com/doc/offiaccount/Getting_Started/Overview.html)
- [WeChat MP API call frequency limits (45009)](https://developers.weixin.qq.com/doc/offiaccount/Message_Management/API_Call_Limits.html)
- [WeChat MP Free Publish API documentation](https://developers.weixin.qq.com/doc/offiaccount/Publish/Publish.html)
- [WeChat Official Accounts Platform](https://mp.weixin.qq.com/)

## More about WeChat Official Accounts

- [All 8 WeChat Official Account APIs](https://feedmcp.com/apis/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [WeChat Search & WeChat Index APIs](https://feedmcp.com/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [WeChat MP data API comparison](https://feedmcp.com/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Fixing WeChat 200013 rate limits](https://feedmcp.com/answers/wechat-error-200013-rate-limit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

## Other official API pricing guides

- [YouTube Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [TikTok Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Instagram Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [X (Twitter) Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Reddit Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Telegram Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Xiaohongshu (RedNote) Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

---

HTML version: https://feedmcp.com/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing
