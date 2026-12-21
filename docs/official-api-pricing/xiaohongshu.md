---
title: "Is There an Official Xiaohongshu (RedNote) API? (2026) Open Platform, PGY & Pricing | FeedMCP"
description: "Xiaohongshu's official open platform has no per-call fee but is strictly for verified merchants, Spotlight ad accounts and corporate PGY partners—offering zero public note-search or comment API. Compare with FeedMCP ($0.03–$0.04/call)."
canonical: "https://feedmcp.com/official-api-pricing/xiaohongshu/"
---
[Official API Pricing](../official-api-pricing.md) / Xiaohongshu (RedNote)


# Is There an Official Xiaohongshu (RedNote) API? (2026) Open Platform, PGY & Pricing

**Xiaohongshu (RedNote) does not charge per-call API fees ($0), but its official open platform offers zero public note-search, external post or comment APIs for general developers**: `open.xiaohongshu.com` is built strictly for verified merchants (shop/ERP orders), while Spotlight (Juguang) and Pugongying (PGY) commercial APIs require verified Chinese corporate accounts, active ad spend or agency approval and only expose your own authorized data. With **FeedMCP**, you skip enterprise onboarding, personal cookies and 461 captcha blocks: across 22 Xiaohongshu endpoints, note details, comments, replies, user profiles and user notes cost **$0.03/call** (note details cost $0.10 when the backup route serves them), while note search (with multi-upstream auto-fallback) and 15 PGY creator/keyword endpoints cost **$0.04/call**—with $0.10 free trial credit and failed calls free.

Verified 2026-12-21 · Live FeedMCP prices synced from [prices.json](https://feedmcp.com/prices.json)

## What does the official Xiaohongshu (RedNote) API cost? Quotas & access rules

Xiaohongshu divides official developer access strictly into verified corporate merchant, advertising and creator-marketplace portals—none of which expose general public content search:

| Official portal | Official fee | Eligibility requirements | What it covers / excludes |
| --- | --- | --- | --- |
| Open Platform (`open.xiaohongshu.com`) | $0 (merchant/ISV onboarding) | Verified corporate entity + Xiaohongshu store or approved ERP ISV | Manages **your own/authorized store** listings, inventory and orders; no public note search or comments |
| Spotlight Marketing API (`ad-market.xiaohongshu.com`) | $0 (active ad account required) | Approved advertiser or agency account in active spendable status | Manages **your own** ad campaigns, creatives and reporting; no organic competitor search |
| Pugongying (PGY) Creator Portal | $0 (corporate verification separate) | Verified corporate Professional account + brand/agency approval | Commercial creator collaboration portal; inaccessible to individual developers or global AI apps |
| Public note search & external comments API | **Not offered officially** | No self-serve access | Xiaohongshu does not open public keyword search or external comment scraping to developers |

## When the official API is enough

- You operate a verified Xiaohongshu store and need to sync orders, inventory and fulfillment with your ERP.
- You are an advertiser or agency automating your own Spotlight ad campaigns and conversion tracking.

## Where the official API runs out or blocks you

- **Zero official public search or comment endpoints:** Brand sentiment tracking, product research and AI agents reading Xiaohongshu notes have no official API route.
- **DIY scrapers break on `xsec_token`, 461 captchas and bans:** Open-source scrapers require constant QR-code cookie rotation and quickly lose burner accounts to 461 anti-bot checks.
- **Analytics SaaS tools are web-only and expensive:** Chinese social analytics dashboards lock data behind annual subscriptions for human viewing rather than pay-per-call API/MCP automation.

## What the same jobs cost with FeedMCP

FeedMCP exposes 22 normalized Xiaohongshu & PGY endpoints with no login, no subscription, automatic fallback on search and zero charge on failures:

| Job | Endpoint | Price | Estimated cost | Failure & empty rule |
| --- | --- | --- | --- | --- |
| Search public notes by keyword (multi-upstream fallback) | [`xiaohongshu.notes.search`](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.04 ($0.05 / $0.07 / $0.09 / $0.10 / $0.12 on automatic fallback)** | 1,000 base calls $40.00 | Failures free; empty search billed |
| Note text, images, tags & engagement metrics | [`xiaohongshu.notes.get`](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.03 ($0.07 / $0.10 on automatic fallback)** | 1,000 base calls $30.00 | Failures, timeouts & 404 free |
| Paginated comments on a public note | [`xiaohongshu.notes.comments.list`](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.03 ($0.07 / $0.10 on automatic fallback)** | 1,000 base calls $30.00 | Failures, timeouts & 404 free |
| List a creator's public notes | [`xiaohongshu.users.notes.list`](https://feedmcp.com/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.03** | 1,000 base calls $30.00 | Failures, timeouts & 404 free |
| Search PGY creators by niche/keyword | [`xiaohongshu.pgy.creators.search`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.06** | 1,000 base calls $60.00 | Failures free; empty search billed |
| PGY creator profile, rate cards & performance | [`xiaohongshu.pgy.creators.get`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) | **$0.06** | 1,000 base calls $60.00 | Failures, timeouts & 404 free |

## Call it in 3 lines or from your AI (MCP)

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing) for **$0.10 free trial credit** (no card), or connect the hosted MCP server `https://api.feedmcp.com/mcp` directly to ChatGPT, Claude, Cursor or Codex (OAuth 2.1 supported). Every call supports `X-Max-Price`, 24-hour `Idempotency-Key` deduplication and per-key spend caps.

### cURL

```bash
curl "https://api.feedmcp.com/v1/xiaohongshu/notes/comments/list?id=69edd938000000001b0222be" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.03"
```

### Ask your AI over MCP

> Search Xiaohongshu for high-engagement notes on portable espresso makers and summarize the top 5 buyer complaints from the comments

## Why teams pick FeedMCP

- **Zero charge on failures, timeouts or 404s**: unlike providers that still bill when an upstream platform fails or times out, FeedMCP marks every response with `charged` and bills only on success.
- **No monthly floor & non-expiring credit**: pay per call with $0.10 free trial credit (no card, no enterprise contract).
- **One normalized JSON schema across 21 platforms**: cut LLM token overhead and reuse one parser across global & Chinese platforms.
- **Built-in spend guardrails**: per-key spend caps, `X-Max-Price` per-call ceilings and 24-hour `Idempotency-Key` replay.

## Frequently asked questions

### Does Xiaohongshu (RedNote) have an official API for searching public notes?

No. Xiaohongshu's official open platform is strictly for verified e-commerce stores and advertisers managing their own accounts—it does not expose public note search or external comment endpoints.

### How much do Xiaohongshu endpoints cost on FeedMCP?

Note details, comments, replies, user profiles and user notes are **$0.03/call** (note details cost $0.10 when the backup route serves them); note search (with multi-upstream auto-fallback) and 15 PGY creator analytics endpoints are **$0.04/call**, with no monthly fee and failed calls free.

### Why is Xiaohongshu note search $0.04/call while note details and comments are $0.03/call?

Search faces the strictest anti-bot defenses on Xiaohongshu, so FeedMCP routes `xiaohongshu.notes.search` across automatic multi-upstream fallbacks for reliability—while still charging $0 on any failure or timeout.

### Do I need a RedNote account, cookies or `xsec_token` to use FeedMCP?

No. Calls never touch your personal account, eliminating cookie expiration, 461 captchas and ban risks.

## Official sources

Official Xiaohongshu (RedNote) pricing and quota details verified on 2026-12-21 from:

- [Xiaohongshu Open Platform (Merchants & ISVs)](https://open.xiaohongshu.com/)
- [Xiaohongshu Spotlight Marketing Platform](https://ad-market.xiaohongshu.com/)
- [Xiaohongshu Pugongying (PGY) Creator Platform](https://pgy.xiaohongshu.com/)

## More about Xiaohongshu (RedNote)

- [All 22 Xiaohongshu (RedNote) endpoints](https://feedmcp.com/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Xiaohongshu MCP server setup](https://feedmcp.com/mcp/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Xiaohongshu API options compared](https://feedmcp.com/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Fixing Xiaohongshu 461 & xsec_token errors](https://feedmcp.com/answers/xiaohongshu-error-461-xsec-token/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

## Other official API pricing guides

- [YouTube Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [TikTok Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Instagram Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [X (Twitter) Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Reddit Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [Telegram Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)
- [WeChat Official Accounts Official API Pricing & Limits](https://feedmcp.com/official-api-pricing/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing)

---

HTML version: https://feedmcp.com/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-official-api-pricing
