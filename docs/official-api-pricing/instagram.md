---
title: "Is the Instagram Graph API Free? (2026) Rate Limits, 30-Hashtag Cap & Pricing | FeedMCP"
description: "Meta charges $0 for the Instagram Graph API, but enforces Professional accounts, App Review, application-level rate limits and a strict 30 unique hashtags per 7-day cap. Compare with FeedMCP from $0.002/call."
canonical: "https://feedmcp.com/official-api-pricing/instagram/"
---
[Official API Pricing](../official-api-pricing.md) / Instagram


# Is the Instagram Graph API Free? (2026) Rate Limits, 30-Hashtag Cap & Pricing

**The Instagram Graph API is free ($0) from Meta, with no per-call fees, but access is tightly gated**: it requires an Instagram Professional account (Business or Creator), Meta App Review and Business Verification for external users, caps Hashtag Search and Business Discovery at platform rate limits (typically 200 calls/user/hour) and **at most 30 unique hashtags per rolling 7-day window**, and cannot read personal public accounts or external post comments. With **FeedMCP**, you skip Meta App Review and Facebook Page linking: profiles cost **$0.002/call**, posts, comments, Reels search and hashtag posts cost **$0.003/call**, and video transcripts cost **$0.006/call**—with $0.10 free trial credit and failed calls free.

Verified 2026-12-10 · Live FeedMCP prices synced from [prices.json](https://feedmcp.com/prices.json)

## What does the official Instagram API cost? Quotas & access rules

Meta does not charge monetary fees for the Instagram Graph API, but separates endpoints into strict permission and rate-limit buckets:

| Official capability / endpoint | Price | Rate limits & caps | Permissions & key constraints |
| --- | --- | --- | --- |
| Business Discovery (`business_discovery`) | $0 | Platform rate limit: ~**200 calls × active users / hour** | **Only inspects other Business/Creator accounts**—cannot read personal public profiles or fetch external post comments |
| Hashtag Search (`ig_hashtag_search`) | $0 | **30 unique hashtags per rolling 7-day window**; Platform rate limit | Requires linked Facebook Page and `Instagram Public Content Access` App Review |
| Own media, Insights & publishing | $0 | Dynamic BUC formula; max 100 published posts per rolling 24h | Limited to your own / OAuth-authorized Professional accounts; external apps require App Review |
| Meta Ad Library API | $0 | Identity-verified developer access | Requires ID verification and app setup; returns raw ad payloads |

## When the official API is enough

- You are building a publishing scheduler, comment-moderation inbox or Insights dashboard for opted-in Business/Creator accounts.
- You only look up a handful of brand Business profiles and already maintain an approved Meta developer app.

## Where the official API runs out or blocks you

- **Hard 30-hashtag / 7-day ceiling:** Trend discovery, brand monitoring and AI agents blow past 30 unique hashtags within hours—and querying media for a cached hashtag ID still consumes a slot.
- **No external post comments or personal public accounts:** Business Discovery cannot pull comment threads on competitor posts and fails on public non-Business accounts.
- **Heavy Meta App Review & Business Verification:** Unlocking `Instagram Public Content Access` requires screencast reviews, business verification and Facebook Page linkage.

## What the same jobs cost with FeedMCP

FeedMCP provides 9 normalized Instagram public endpoints (plus Meta Ad Library endpoints under the same key), with no Meta app review and free failed calls:

| Job | Endpoint | Price | Estimated cost | Failure & empty rule |
| --- | --- | --- | --- | --- |
| Any public Instagram profile & follower stats | [`instagram.users.get`](https://feedmcp.com/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.002** | 1,000 profiles = $2.00 | Failures, timeouts & 404 free |
| List a public account's posts & Reels | [`instagram.users.posts.list`](https://feedmcp.com/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.003** | ~84 pages ≈ $0.25 per 1,000 posts | Failures, timeouts & 404 free |
| Paginated comments on any public post | [`instagram.posts.comments.list`](https://feedmcp.com/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.003** | ~50 pages ≈ $0.15 per 1,000 comments | Failures, timeouts & 404 free |
| Posts by hashtag (no 30-hashtag/7-day cap) | [`instagram.hashtags.posts.list`](https://feedmcp.com/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.003** | $0.003 / page, unlimited hashtags | Failures free; empty search billed |
| Search public Reels by keyword | [`instagram.reels.search`](https://feedmcp.com/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.003** | $0.003 / page | Failures free; empty search billed |
| Extract public Reel / video transcript | [`instagram.posts.transcript.get`](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.006** | 1,000 videos = $6.00 (no transcript = free) | Failures, timeouts & 404 free |

## Call it in 3 lines or from your AI (MCP)

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) for **$0.10 free trial credit** (no card), or connect the hosted MCP server `https://api.feedmcp.com/mcp` directly to ChatGPT, Claude, Cursor or Codex (OAuth 2.1 supported). Every call supports `X-Max-Price`, 24-hour `Idempotency-Key` deduplication and per-key spend caps.

### cURL

```bash
curl "https://api.feedmcp.com/v1/instagram/hashtags/posts/list?keyword=camping" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.003"
```

### Ask your AI over MCP

> Pull top Instagram posts for #camping and summarize audience feedback from the top 2 posts' comments

## Why teams pick FeedMCP

- **Zero charge on failures, timeouts or 404s**: unlike providers that still bill when an upstream platform fails or times out, FeedMCP marks every response with `charged` and bills only on success.
- **No monthly floor & non-expiring credit**: pay per call with $0.10 free trial credit (no card, no enterprise contract).
- **One normalized JSON schema across 21 platforms**: cut LLM token overhead and reuse one parser across global & Chinese platforms.
- **Built-in spend guardrails**: per-key spend caps, `X-Max-Price` per-call ceilings and 24-hour `Idempotency-Key` replay.

## Frequently asked questions

### Is the Instagram Graph API free in 2026?

Yes—Meta charges $0 per call. The real hurdles are Professional-account requirements, Meta App Review, application-level Platform Rate Limits and the 30 unique hashtags per 7-day rolling cap.

### Can the official Instagram API read comments on another account's public post?

No. Official comment endpoints are restricted to accounts you manage. FeedMCP's `instagram.posts.comments.list` reads comments on public posts at $0.003/page with no Meta app setup.

### How do I search more than 30 Instagram hashtags per week?

FeedMCP's `instagram.hashtags.posts.list` ($0.003/page) and `instagram.reels.search` ($0.003/page) have no 30-hashtag rolling cap and require no Facebook Page linkage.

### Do I need an Instagram login or Meta developer app to use FeedMCP?

No. FeedMCP reads public data only—sign up with an email for $0.10 free trial credit, and failed calls are never charged.

## Official sources

Official Instagram pricing and quota details verified on 2026-12-10 from:

- [Meta: Instagram Platform overview](https://developers.facebook.com/docs/instagram-platform/)
- [Meta: Instagram Business Discovery reference](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/business_discovery)
- [Meta: Instagram Hashtag Search & 30-hashtag limit](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-hashtag-search)
- [Meta Graph API rate limiting overview](https://developers.facebook.com/docs/graph-api/overview/rate-limiting/)

## More about Instagram

- [All 9 Instagram API endpoints](https://feedmcp.com/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Instagram MCP server setup](https://feedmcp.com/mcp/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Meta Ad Library API endpoints](https://feedmcp.com/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

## Other official API pricing guides

- [YouTube Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [TikTok Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [X (Twitter) Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Reddit Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Telegram Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [WeChat Official Accounts Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Xiaohongshu (RedNote) Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

---

HTML version: https://feedmcp.com/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing
