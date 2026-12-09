---
title: "X (Twitter) Official API Pricing (2026): Pay-Per-Use Rates ($0.005/Post) vs FeedMCP | FeedMCP"
description: "In 2026, X replaced legacy Free/Basic ($200/mo)/Pro ($5,000/mo) plans with pay-per-use credits: $0.005 per post read ($5/1k) and $0.010 per user read ($10/1k). Compare with FeedMCP search ($0.005/page ≈ $0.25/1k) and $0.0003/item routes."
canonical: "https://feedmcp.com/official-api-pricing/x/"
---
[Official API Pricing](../official-api-pricing.md) / X (Twitter)


# X (Twitter) Official API Pricing (2026): Pay-Per-Use Rates ($0.005/Post) vs FeedMCP

**In 2026, the official X (Twitter) API has no permanent free tier for reading public data**: X phased out its legacy Free, Basic ($200/mo) and Pro ($5,000/mo) subscriptions in favor of prepaid pay-per-use credits—charging **$0.005 per post read ($5.00 per 1,000 posts)**, **$0.010 per user/follower read ($10.00 per 1,000 users)**, and **$0.015 to create a post ($0.20 with a URL)**, with Enterprise contracts required above 3M reads/month. For read-only workloads and AI agents, **FeedMCP** charges **$0.005/page** for keyword search (~**$0.25 per 1,000 search posts** at 20 per page), **$0.002/call** for post details, replies and X Articles, and **$0.0003/item** (**$0.30 per 1,000**) for quotes, mentions and full threads—with $0.10 free trial credit and failed calls free.

Verified 2026-12-09 · Live FeedMCP prices synced from [prices.json](https://feedmcp.com/prices.json)

## What does the official X (Twitter) API cost? Quotas & access rules

Under X's pay-per-use credit rate card in the X Developer Console, removing the $200/month floor still leaves steep per-resource read prices (X generally deduplicates identical resource reads within a 24-hour UTC window):

| Official X resource / action | Official credit rate | Cost per 1,000 items | Notes |
| --- | --- | --- | --- |
| Post Read (tweets returned) | **$0.005 / post** | **$5.00** | Billed per post returned across search, timelines and replies |
| User / Follower / Following Read | **$0.010 / user** | **$10.00** | Reading 1,000 followers or user profiles costs $10 |
| Owned Reads (your own account) | $0.001 / resource | $1.00 | Discounted rate strictly for your own authenticated account data |
| Create Post / Send DM | $0.015 / request | $15.00 | Creating a post containing a URL/link costs **$0.200 / request** |
| Monthly cap & Enterprise | Capped at 3M reads/mo | Custom Enterprise | Legacy Basic ($200/mo) and Pro ($5,000/mo) phased out; >3M reads/mo requires Enterprise |

## When the official API is enough

- Your application must perform write actions: posting tweets, replying, sending DMs or managing bookmarks.
- You require sub-second Filtered Streams or only read your own authenticated account (Owned Reads at $0.001/resource).

## Where the official API runs out or blocks you

- **$5 per 1,000 posts and $10 per 1,000 users adds up fast:** Pulling 20 pages of search (~400 tweets) for an AI research run costs ~$2.00 on X official vs $0.10 on FeedMCP.
- **No built-in video transcripts or cross-platform schema:** Summarizing X video posts requires your own download + transcription pipeline, and every other platform requires a separate parser.
- **Hard 3M cap before Enterprise:** High-volume public monitoring hits the 3M monthly read cap and forces custom Enterprise contracts.

## What the same jobs cost with FeedMCP

FeedMCP offers 21 read-only X (Twitter) public endpoints billed per page or per item at a fraction of X's credit rates, with failed calls free:

| Job | Endpoint | Price | Estimated cost | Failure & empty rule |
| --- | --- | --- | --- | --- |
| Search posts by keyword (~20 per page) | [`x.posts.search`](https://feedmcp.com/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.005** | ~50 pages ≈ **$0.25** (vs $5.00 official) | Failures free; empty search billed |
| List a user's public posts (~20/page) | [`x.users.posts.list`](https://feedmcp.com/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.002** | ~50 pages ≈ **$0.10** (vs $5.00 official) | Failures, timeouts & 404 free |
| List a user's followers (paginated) | [`x.users.followers.list`](https://feedmcp.com/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.002** | ~50 pages ≈ **$0.10** (vs $10.00 official) | Failures, timeouts & 404 free |
| Read a full thread (billed per item) | [`x.posts.thread.list`](https://feedmcp.com/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.0003 per item ($0.0003–0.015 a call)** | 1,000 items = **$0.30** (vs $5.00 official) | Failures, timeouts & 404 free |
| List quote tweets (billed per item) | [`x.posts.quotes.list`](https://feedmcp.com/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.0003 per item ($0.0003–0.006 a call)** | 1,000 items = **$0.30** (vs $5.00 official) | Failures, timeouts & 404 free |
| Read full X Article text | [`x.posts.article.get`](https://feedmcp.com/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.002** | 1,000 articles = $2.00 | Failures, timeouts & 404 free |
| Extract X video post transcript | [`x.posts.transcript.get`](https://feedmcp.com/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.006** | 1,000 videos = $6.00 (no transcript = free) | Failures, timeouts & 404 free |

## Call it in 3 lines or from your AI (MCP)

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) for **$0.10 free trial credit** (no card), or connect the hosted MCP server `https://api.feedmcp.com/mcp` directly to ChatGPT, Claude, Cursor or Codex (OAuth 2.1 supported). Every call supports `X-Max-Price`, 24-hour `Idempotency-Key` deduplication and per-key spend caps.

### cURL

```bash
curl "https://api.feedmcp.com/v1/x/posts/search?keyword=camping" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.005"
```

### Ask your AI over MCP

> Search X for recent high-engagement posts about AI coding agents and summarize the full thread of the top post

## Why teams pick FeedMCP

- **Zero charge on failures, timeouts or 404s**: unlike providers that still bill when an upstream platform fails or times out, FeedMCP marks every response with `charged` and bills only on success.
- **No monthly floor & non-expiring credit**: pay per call with $0.10 free trial credit (no card, no enterprise contract).
- **One normalized JSON schema across 21 platforms**: cut LLM token overhead and reuse one parser across global & Chinese platforms.
- **Built-in spend guardrails**: per-key spend caps, `X-Max-Price` per-call ceilings and 24-hour `Idempotency-Key` replay.

## Frequently asked questions

### Does the official X (Twitter) API still have a Free or $200/month Basic tier in 2026?

No. X phased out legacy Free, Basic ($200/mo) and Pro ($5,000/mo) subscriptions and moved developers to pay-per-use credits: $0.005 per post read ($5/1k) and $0.010 per user read ($10/1k), with no permanent free read tier.

### How much do 1,000 X posts cost on the official API vs FeedMCP?

Official X API credits charge **$5.00** for 1,000 post reads ($0.005 each). FeedMCP costs **~$0.25** for 1,000 posts via `x.posts.search` ($0.005/page of ~20 posts), or **$0.30** for 1,000 quotes, mentions or thread items ($0.0003/item).

### How does FeedMCP per-item pricing work on X endpoints?

Endpoints like `x.posts.quotes.list`, `x.users.mentions.list` and `x.posts.thread.list` charge $0.0003 per item returned (with a per-call floor and cap), so short threads cost fractions of a cent and missing objects are free.

### Can FeedMCP post tweets or send DMs?

No. FeedMCP is read-only for public data. Use the official X API whenever your app needs to publish posts, reply or send DMs.

## Official sources

Official X (Twitter) pricing and quota details verified on 2026-12-09 from:

- [X API official pricing documentation](https://docs.x.com/x-api/getting-started/pricing)
- [X API rate limits reference](https://docs.x.com/x-api/fundamentals/rate-limits)
- [X Developer Portal products](https://developer.x.com/en/portal/products)

## More about X (Twitter)

- [All 21 X (Twitter) API endpoints](https://feedmcp.com/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [X per-item pricing guide](https://feedmcp.com/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [X (Twitter) API cost comparison](https://feedmcp.com/compare/x-twitter-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

## Other official API pricing guides

- [YouTube Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [TikTok Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Instagram Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Reddit Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Telegram Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [WeChat Official Accounts Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Xiaohongshu (RedNote) Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

---

HTML version: https://feedmcp.com/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing
