---
title: "Is the Reddit API Free? (2026) 100 QPM Limits, $0.24/1k Pricing & Access Rules | FeedMCP"
description: "Reddit's Data API is free (100 QPM) only for pre-approved non-commercial use. Commercial access ($0.24/1k baseline) has no self-serve checkout and requires a contract. Compare with FeedMCP at $0.004/call."
canonical: "https://feedmcp.com/official-api-pricing/reddit/"
---
[Official API Pricing](../official-api-pricing.md) / Reddit


# Is the Reddit API Free? (2026) 100 QPM Limits, $0.24/1k Pricing & Access Rules

**Reddit's official Data API is free ($0, 100 queries per minute per OAuth client averaged over 10 minutes) only for pre-approved non-commercial projects**; commercial usage (historically benchmarked at **$0.24 per 1,000 API calls**) has **no self-serve checkout**, requires a custom business agreement with Reddit, and Reddit has heavily restricted new public API applications. With **FeedMCP**, you can query public Reddit posts, search, subreddit feeds, comment trees and subreddit profiles at **$0.004/call** (and video transcripts at **$0.006/call**) with no OAuth approval or enterprise contract—$0.10 free trial credit (up to 25 calls) and failed calls free.

Verified 2026-12-10 · Live FeedMCP prices synced from [prices.json](https://feedmcp.com/prices.json)

## What does the official Reddit API cost? Quotas & access rules

Following Reddit's Data API policy overhaul and ongoing public-access restrictions, official access is split into strictly vetted tiers:

| Official tier / program | Price | Rate limits & caps | Eligibility & key constraints |
| --- | --- | --- | --- |
| Non-commercial Data API | $0 (Free) | **100 QPM per OAuth client** (10-min rolling avg) | Pre-approval required; strictly non-commercial (no SaaS, paid products or unauthorized AI ingestion) |
| Commercial Data API / Enterprise | Historical reference: **$0.24 / 1,000 calls**; current price by contract | Per custom contract | **No self-serve sign-up**; requires manual commercial review and enterprise licensing agreement |
| Developer Platform (Devvit) | $0 (on-platform apps) | Hosted inside Reddit | Built for in-subreddit apps and moderation tools, not external analytics pipelines or external AI agents |

## When the official API is enough

- You are building a strictly non-commercial moderation bot or an in-subreddit Devvit app for a community you manage.
- You are an enterprise with a commercial licensing budget negotiating direct data access with Reddit.

## Where the official API runs out or blocks you

- **Stuck between "non-commercial only" and enterprise contracts:** Any commercial SaaS, agency or AI product is ineligible for the free tier, yet Reddit offers no self-serve credit card plan.
- **Tightened public API approvals:** New public API access requests are heavily gated and frequently declined or delayed, blocking rapid prototyping.
- **Nested comments and video transcripts take extra plumbing:** Raw Reddit payloads require extra calls for deep threads and do not include video transcripts.

## What the same jobs cost with FeedMCP

FeedMCP provides 6 normalized Reddit public data endpoints with instant sign-up, hosted MCP and zero charge on failures:

| Job | Endpoint | Price | Estimated cost | Failure & empty rule |
| --- | --- | --- | --- | --- |
| Search Reddit posts by keyword, sort & time | [`reddit.posts.search`](https://feedmcp.com/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.004** | ~40 pages ≈ $0.16 per 1,000 posts | Failures free; empty search billed |
| List posts from a subreddit (hot/new/top) | [`reddit.subreddits.posts.list`](https://feedmcp.com/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.004** | ~40 pages ≈ $0.16 per 1,000 posts | Failures, timeouts & 404 free |
| Fetch comments on a Reddit post | [`reddit.posts.comments.list`](https://feedmcp.com/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.004** | $0.004 / page | Failures, timeouts & 404 free |
| Single post body, score & metadata | [`reddit.posts.get`](https://feedmcp.com/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.004** | 1,000 posts = $4.00 | Failures, timeouts & 404 free |
| Subreddit metadata & subscriber count | [`reddit.subreddits.get`](https://feedmcp.com/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.004** | 1,000 subreddits = $4.00 | Failures, timeouts & 404 free |
| Extract Reddit video post transcript | [`reddit.posts.transcript.get`](https://feedmcp.com/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.006** | 1,000 videos = $6.00 (no transcript = free) | Failures, timeouts & 404 free |

## Call it in 3 lines or from your AI (MCP)

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) for **$0.10 free trial credit** (no card), or connect the hosted MCP server `https://api.feedmcp.com/mcp` directly to ChatGPT, Claude, Cursor or Codex (OAuth 2.1 supported). Every call supports `X-Max-Price`, 24-hour `Idempotency-Key` deduplication and per-key spend caps.

### cURL

```bash
curl "https://api.feedmcp.com/v1/reddit/subreddits/posts/list?id=camping&sort=top&time=week" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.004"
```

### Ask your AI over MCP

> Pull this week's top posts from r/SaaS and summarize the biggest user pain points from the top thread's comments

## Why teams pick FeedMCP

- **Zero charge on failures, timeouts or 404s**: unlike providers that still bill when an upstream platform fails or times out, FeedMCP marks every response with `charged` and bills only on success.
- **No monthly floor & non-expiring credit**: pay per call with $0.10 free trial credit (no card, no enterprise contract).
- **One normalized JSON schema across 21 platforms**: cut LLM token overhead and reuse one parser across global & Chinese platforms.
- **Built-in spend guardrails**: per-key spend caps, `X-Max-Price` per-call ceilings and 24-hour `Idempotency-Key` replay.

## Frequently asked questions

### Is the Reddit API still free in 2026?

Only for pre-approved, strictly non-commercial apps (capped at 100 QPM). Commercial products and unvetted AI pipelines cannot use the free tier, and Reddit has heavily restricted new public API requests.

### Can I pay $0.24 per 1,000 calls to Reddit with a credit card?

No. Reddit has no self-serve commercial billing portal; commercial access requires negotiating a custom contract with Reddit.

### How can indie developers or AI agents read public Reddit threads on demand?

FeedMCP offers 6 read-only Reddit endpoints—search, subreddit feeds, post details and comments at $0.004/call, plus video transcripts at $0.006/call—with no monthly plan and $0.10 free trial credit (25 calls).

### Are failed Reddit calls or deleted posts billed on FeedMCP?

No. Deleted posts, timeouts and platform errors return `charged: false`.

## Official sources

Official Reddit pricing and quota details verified on 2026-12-10 from:

- [Reddit Help: Data API Wiki](https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki)
- [Reddit Data API Terms](https://www.reddit.com/wiki/api-terms/)
- [Reddit Developer Platform (Devvit)](https://developers.reddit.com/)

## More about Reddit

- [All 6 Reddit API endpoints](https://feedmcp.com/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Reddit MCP server setup](https://feedmcp.com/mcp/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Cross-platform search & brand monitoring APIs](https://feedmcp.com/roles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

## Other official API pricing guides

- [YouTube Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [TikTok Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Instagram Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [X (Twitter) Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Telegram Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [WeChat Official Accounts Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Xiaohongshu (RedNote) Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

---

HTML version: https://feedmcp.com/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing
