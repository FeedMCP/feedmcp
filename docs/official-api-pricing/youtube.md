---
title: "Is the YouTube Data API Free? (2026) Quota Costs, 100-Search Limit & Pricing | FeedMCP"
description: "YouTube Data API v3 costs $0, but defaults to 10,000 quota units/day (100 units per search, captions.download requires edit rights). Compare with FeedMCP pay-per-call from $0.002."
canonical: "https://feedmcp.com/official-api-pricing/youtube/"
---
[Official API Pricing](../official-api-pricing.md) / YouTube


# Is the YouTube Data API Free? (2026) Quota Costs, 100-Search Limit & Pricing

**The YouTube Data API v3 is free ($0), but every Google Cloud project defaults to 10,000 quota units per day** (reset at midnight Pacific Time): `search.list` costs 100 units per call (at most 100 search pages/day), `captions.download` costs 200 units and requires edit permission on the video, and raising quota requires passing Google's compliance audit. With **FeedMCP**, YouTube search, video details, channel lists and comments cost **$0.002/call**, and public video transcripts cost **$0.006/call** with no daily quota and no Google Cloud setup—new accounts get $0.10 free trial credit (up to 50 calls) and failed calls are free.

Verified 2026-12-07 · Live FeedMCP prices synced from [prices.json](https://feedmcp.com/prices.json)

## What does the official YouTube API cost? Quotas & access rules

Google meters the YouTube Data API v3 by daily quota units instead of dollars. Every request—including pagination pages—deducts units from the project pool:

| Official method | What it reads | Quota cost / call | Default daily ceiling (10,000 units) |
| --- | --- | --- | --- |
| `search.list` | Search videos, channels or playlists by keyword | **100 units** | At most **100 search pages/day** (spending the entire pool) |
| `videos.list` | Video title, view/like counts and metadata by ID | 1 unit | Shared across the 10,000-unit pool |
| `commentThreads.list` | Top-level comments for a video (up to 100/call) | 1 unit | Shared across the 10,000-unit pool |
| `channels.list` / `playlistItems.list` | Channel metadata and uploads playlist videos | 1 unit | Shared across the 10,000-unit pool |
| `captions.list` | List available caption tracks on a video | 50 units | At most 200 calls/day |
| `captions.download` | Download caption track text | **200 units** | At most 50 calls/day, **only on videos you can edit** |

## When the official API is enough

- You already have known video or channel IDs and only run up to a few thousand `videos.list`, `channels.list` or `commentThreads.list` calls per day (1 unit each fits comfortably inside 10,000 free units).
- You need to upload videos, manage your own playlists or read private YouTube Analytics data for your own channel.

## Where the official API runs out or blocks you

- **Keyword search exhausts quota immediately:** At 100 units per `search.list` call, monitoring 30 keywords across 3 pages burns 9,000 of your 10,000 daily units.
- **No public video transcripts:** `captions.download` requires caption edit permissions on the target video, so it cannot fetch transcripts from arbitrary public YouTube videos for AI summarization.
- **Quota extensions require a compliance audit:** Getting above 10,000 units/day requires submitting Google's Audit and Quota Extension Form and passing policy review.

## What the same jobs cost with FeedMCP

FeedMCP exposes 8 normalized YouTube public data endpoints with no daily quota, no Google Cloud project and zero charge on failures or missing transcripts:

| Job | Endpoint | Price | Estimated cost | Failure & empty rule |
| --- | --- | --- | --- | --- |
| Search videos by keyword (~20 per page) | [`youtube.videos.search`](https://feedmcp.com/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.002** | ~50 pages ≈ $0.10 per 1,000 videos | Failures free; empty search billed |
| Video metadata, views, likes & stats | [`youtube.videos.get`](https://feedmcp.com/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.002** | 1,000 videos = $2.00 | Failures, timeouts & 404 free |
| List comments on a video (paginated) | [`youtube.videos.comments.list`](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.002** | ~50 pages ≈ $0.10 per 1,000 comments | Failures, timeouts & 404 free |
| Extract public video transcript & timestamps | [`youtube.videos.transcript.get`](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.006** | 1,000 videos = $6.00 (no transcript = free) | Failures, timeouts & 404 free |
| List a channel's videos or Shorts | [`youtube.channels.videos.list`](https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.002** | ~34 pages ≈ $0.068 per 1,000 videos | Failures, timeouts & 404 free |
| Channel profile & subscriber count | [`youtube.channels.get`](https://feedmcp.com/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.002** | 1,000 channels = $2.00 | Failures, timeouts & 404 free |

## Call it in 3 lines or from your AI (MCP)

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) for **$0.10 free trial credit** (no card), or connect the hosted MCP server `https://api.feedmcp.com/mcp` directly to ChatGPT, Claude, Cursor or Codex (OAuth 2.1 supported). Every call supports `X-Max-Price`, 24-hour `Idempotency-Key` deduplication and per-key spend caps.

### cURL

```bash
curl "https://api.feedmcp.com/v1/youtube/videos/transcript/get?id=Hz033eUq6Qw" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.006"
```

### Ask your AI over MCP

> Fetch the transcript and top comments for YouTube video Hz033eUq6Qw and summarize the 5 main audience questions

## Why teams pick FeedMCP

- **Zero charge on failures, timeouts or 404s**: unlike providers that still bill when an upstream platform fails or times out, FeedMCP marks every response with `charged` and bills only on success.
- **No monthly floor & non-expiring credit**: pay per call with $0.10 free trial credit (no card, no enterprise contract).
- **One normalized JSON schema across 21 platforms**: cut LLM token overhead and reuse one parser across global & Chinese platforms.
- **Built-in spend guardrails**: per-key spend caps, `X-Max-Price` per-call ceilings and 24-hour `Idempotency-Key` replay.

## Frequently asked questions

### Is the YouTube Data API v3 free in 2026?

Yes—Google charges $0, but defaults every project to 10,000 quota units/day. Basic reads like `videos.list` cost 1 unit, while `search.list` costs 100 units (capped at 100 search pages/day unless you pass a quota audit).

### Can the official YouTube API download transcripts from any public video?

No. `captions.download` costs 200 units and requires edit permissions on the video. FeedMCP's `youtube.videos.transcript.get` extracts public YouTube video transcripts for $0.006/call, with $0 charged if no transcript exists.

### How do I go beyond YouTube's 100 searches per day limit?

You can either apply for a quota extension through Google's compliance audit form, or call FeedMCP's `youtube.videos.search` at $0.002/call with no daily cap and no Google Cloud project.

### Are failed YouTube calls or missing transcripts charged on FeedMCP?

Never. Errors, timeouts, deleted videos and videos without captions return `charged: false`.

## Official sources

Official YouTube pricing and quota details verified on 2026-12-07 from:

- [YouTube Data API: Getting started & quota usage](https://developers.google.com/youtube/v3/getting-started)
- [YouTube Data API: Quota cost calculator](https://developers.google.com/youtube/v3/determine_quota_cost)
- [YouTube Data API: search.list reference](https://developers.google.com/youtube/v3/docs/search/list)
- [YouTube Data API: captions.download reference](https://developers.google.com/youtube/v3/docs/captions/download)
- [YouTube API Services: Quota and compliance audits](https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits)

## More about YouTube

- [All 8 YouTube API endpoints](https://feedmcp.com/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [YouTube MCP server setup](https://feedmcp.com/mcp/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Cross-platform video transcripts API](https://feedmcp.com/roles/transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

## Other official API pricing guides

- [TikTok Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Instagram Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [X (Twitter) Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Reddit Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Telegram Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [WeChat Official Accounts Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Xiaohongshu (RedNote) Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

---

HTML version: https://feedmcp.com/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing
