---
title: "Is the TikTok API Free? (2026) Display, Research & Commercial API Limits | FeedMCP"
description: "Official TikTok APIs cost $0, but Display API only reads opted-in users and Research API is strictly non-commercial academic (1,000 req/day). Compare with FeedMCP from $0.002/call."
canonical: "https://feedmcp.com/official-api-pricing/tiktok/"
---
[Official API Pricing](../official-api-pricing.md) / TikTok


# Is the TikTok API Free? (2026) Display, Research & Commercial API Limits

**Official TikTok APIs charge $0, but there is no official commercial API for searching public TikTok videos, comments, trends or TikTok Shop**: Display API only reads data for users who sign into your app via OAuth (600 req/min), Research API is restricted to vetted academic/non-profit researchers (1,000 req/day, strictly non-commercial), and Commercial Content API focuses on ad transparency data. With **FeedMCP**, 15 public TikTok endpoints require no app review or TikTok login: video search, details, comments, profiles and trends cost **$0.002/call**, Ad Library and TikTok Shop endpoints cost **$0.004/call**, and video transcripts cost **$0.006/call**—with $0.10 free trial credit (up to 50 calls) and failed calls free.

Verified 2026-12-11 · Live FeedMCP prices synced from [prices.json](https://feedmcp.com/prices.json)

## What does the official TikTok API cost? Quotas & access rules

TikTok splits its developer platform into four free ($0) APIs where the real barrier is eligibility and manual app review:

| Official API | Price | Free quota / rate limit | Eligibility & key limits |
| --- | --- | --- | --- |
| Display API (Login Kit) | $0 (Free) | 600 requests/min per endpoint (sliding window) | **Only reads profile & videos of users who log into your app via OAuth**; cannot search arbitrary public accounts |
| Research API | $0 (Free) | Default 1,000 req/day; up to 100,000 records/day | **Approved academic & non-profit researchers only** (US/EU/CA/BR); strictly non-commercial, ~4-week review |
| Content Posting API | $0 (Free) | 6 init req/min per token; ~15 posts/day/creator | Unaudited apps can only post as `SELF_ONLY` (private) for up to 5 test users per 24h |
| Commercial Content API | $0 (Free) | Per approved application | Requires application (~1–2 weeks); transparency data for paid ads/commercial content, not general video or TikTok Shop scraping |

## When the official API is enough

- You are building a creator workflow or publishing SaaS where each creator connects their own account via TikTok Login Kit.
- You are an eligible academic or non-profit researcher running a non-commercial study with weeks of lead time.

## Where the official API runs out or blocks you

- **Commercial apps cannot query public videos or comments:** Research API excludes commercial companies, and Display API cannot inspect external creators who have not logged into your app.
- **No transcripts or TikTok Shop review endpoints:** Cross-border product research (TikTok Shop listings, seller catalogs, buyer reviews) and video transcripts are unavailable via official public APIs.
- **Multi-week manual audits:** Research proposals and app UX reviews take weeks and reject general competitive-intelligence use cases.

## What the same jobs cost with FeedMCP

FeedMCP provides 15 normalized TikTok public data endpoints—including Ad Library, transcripts and TikTok Shop—with zero monthly fee and free failed calls:

| Job | Endpoint | Price | Estimated cost | Failure & empty rule |
| --- | --- | --- | --- | --- |
| Search public videos by keyword, region & time | [`tiktok.videos.search`](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.002** | ~50 pages ≈ $0.10 per 1,000 videos | Failures free; empty search billed |
| Paginated video comments & likes | [`tiktok.videos.comments.list`](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.002** | ~50 pages ≈ $0.10 per 1,000 comments | Failures, timeouts & 404 free |
| List a creator's public videos | [`tiktok.users.videos.list`](https://feedmcp.com/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.002** | ~50 pages ≈ $0.10 per 1,000 videos | Failures, timeouts & 404 free |
| Extract TikTok video transcript & timestamps | [`tiktok.videos.transcript.get`](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.006** | 1,000 videos = $6.00 (no transcript = free) | Failures, timeouts & 404 free |
| Search TikTok Ad Library by keyword/country | [`tiktok.ads.search`](https://feedmcp.com/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.004** | ~50 pages ≈ $0.20 per 1,000 ads | Failures free; empty search billed |
| Fetch TikTok Shop buyer reviews | [`tiktok.shop.products.reviews.list`](https://feedmcp.com/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.004** | Billed per page at $0.004/page | Failures, timeouts & 404 free |

## Call it in 3 lines or from your AI (MCP)

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) for **$0.10 free trial credit** (no card), or connect the hosted MCP server `https://api.feedmcp.com/mcp` directly to ChatGPT, Claude, Cursor or Codex (OAuth 2.1 supported). Every call supports `X-Max-Price`, 24-hour `Idempotency-Key` deduplication and per-key spend caps.

### cURL

```bash
curl "https://api.feedmcp.com/v1/tiktok/videos/search?keyword=camping&region=US" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.002"
```

### Ask your AI over MCP

> Search US TikTok videos for camping and summarize audience pain points from the top video's comments

## Why teams pick FeedMCP

- **Zero charge on failures, timeouts or 404s**: unlike providers that still bill when an upstream platform fails or times out, FeedMCP marks every response with `charged` and bills only on success.
- **No monthly floor & non-expiring credit**: pay per call with $0.10 free trial credit (no card, no enterprise contract).
- **One normalized JSON schema across 21 platforms**: cut LLM token overhead and reuse one parser across global & Chinese platforms.
- **Built-in spend guardrails**: per-key spend caps, `X-Max-Price` per-call ceilings and 24-hour `Idempotency-Key` replay.

## Frequently asked questions

### How much does the official TikTok API cost in 2026?

All official TikTok APIs (Display, Research, Content Posting and Commercial Content) cost $0. The catch is access gating: Research API bans commercial entities, and Display API only reads data for users who explicitly log into your app.

### Can a commercial app use the TikTok Research API?

No. TikTok restricts Research API access to vetted academic and non-profit researchers. Commercial teams needing public video search, comments, ads or TikTok Shop data can use FeedMCP starting at $0.002/call.

### Does FeedMCP support TikTok Shop and video transcripts too?

Yes. FeedMCP covers TikTok Shop product search, details, seller catalogs and buyer reviews ($0.004/call) plus video transcripts ($0.006/call) under the same key.

### Are failed TikTok calls charged on FeedMCP?

No. Timeouts, deleted videos, missing transcripts and upstream errors are always free (`charged: false`).

## Official sources

Official TikTok pricing and quota details verified on 2026-12-11 from:

- [TikTok Display API overview](https://developers.tiktok.com/products/display-api/)
- [TikTok Research API overview](https://developers.tiktok.com/products/research-api/)
- [TikTok Content Posting API overview](https://developers.tiktok.com/products/content-posting-api/)
- [TikTok Commercial Content API overview](https://developers.tiktok.com/products/commercial-content-api/)
- [TikTok API v2 rate limits](https://developers.tiktok.com/doc/tiktok-api-v2-rate-limit/)

## More about TikTok

- [All 15 TikTok API endpoints](https://feedmcp.com/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [TikTok MCP server setup](https://feedmcp.com/mcp/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Douyin & TikTok API comparison](https://feedmcp.com/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

## Other official API pricing guides

- [YouTube Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Instagram Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [X (Twitter) Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Reddit Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Telegram Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [WeChat Official Accounts Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Xiaohongshu (RedNote) Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

---

HTML version: https://feedmcp.com/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing
