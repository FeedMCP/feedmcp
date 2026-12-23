---
title: "FeedMCP Status: 21 Platforms, 194 Endpoints Live Availability | FeedMCP"
description: "Live operational status and availability across all 21 platforms and 194 endpoints on FeedMCP (TikTok, YouTube, X, Xiaohongshu, Douyin, WeChat and more). Updated every 10 minutes from real calls with automatic retries and $0.00 charged on failures."
canonical: "https://feedmcp.com/status/"
---
# FeedMCP Status

Computed from the last 30 minutes of real calls, updated every 10 minutes. Only platform and service errors count, never bad parameters.

Monitoring **21 platforms and 194 endpoints**: **15 / 21 platforms normal** (**83.3%** normal across 18 active platforms), 3 degraded; checked 2026-12-23 13:50 UTC; failed calls cost **$0.00**.

| Platform | Endpoints | Live status | Checked |
| --- | --- | --- | --- |
| [TikTok](https://feedmcp.com/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 15 | Normal | 2026-12-23 12:46 UTC |
| [YouTube](https://feedmcp.com/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | Normal | 2026-12-23 10:44 UTC |
| [Instagram](https://feedmcp.com/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 9 | Normal | 2026-12-23 10:52 UTC |
| [X (Twitter)](https://feedmcp.com/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 21 | Normal | 2026-12-23 13:20 UTC |
| [Threads](https://feedmcp.com/apis/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 5 | Degraded | 2026-12-23 08:38 UTC |
| [Telegram](https://feedmcp.com/apis/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | Normal | 2026-12-18 17:53 UTC |
| [Reddit](https://feedmcp.com/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 6 | Normal | 2026-12-23 08:38 UTC |
| [LinkedIn](https://feedmcp.com/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | No recent calls | 2026-12-23 13:50 UTC |
| [Facebook](https://feedmcp.com/apis/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 5 | Normal | 2026-12-23 10:44 UTC |
| [Pinterest](https://feedmcp.com/apis/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | No recent calls | 2026-12-23 13:50 UTC |
| [Meta Ad Library](https://feedmcp.com/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 5 | Normal | 2026-12-18 09:02 UTC |
| [Google Ads Transparency](https://feedmcp.com/apis/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | No recent calls | 2026-12-23 13:50 UTC |
| [Xiaohongshu (RedNote)](https://feedmcp.com/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 22 | Normal | 2026-12-23 12:02 UTC |
| [Douyin](https://feedmcp.com/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 29 | Normal | 2026-12-23 13:50 UTC |
| [Kuaishou](https://feedmcp.com/apis/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | Normal | 2026-12-23 11:50 UTC |
| [WeChat Official Accounts](https://feedmcp.com/apis/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | Normal | 2026-12-23 13:00 UTC |
| [WeChat Channels](https://feedmcp.com/apis/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 7 | Degraded | 2026-12-23 12:15 UTC |
| [WeChat Search](https://feedmcp.com/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | Normal | 2026-12-23 11:45 UTC |
| [Weibo](https://feedmcp.com/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | Normal | 2026-12-23 12:10 UTC |
| [Zhihu](https://feedmcp.com/apis/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 10 | Degraded | 2026-12-23 11:52 UTC |
| [Bilibili](https://feedmcp.com/apis/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | Normal | 2026-12-23 11:50 UTC |

## How status is computed

| State | Meaning |
| --- | --- |
| Normal | Under 10% platform/service error rate over the last 30 minutes |
| Degraded | 10–50% errors; automatic retries active, retry with Idempotency-Key |
| Down | Over 50% errors; pause batch jobs until recovery |
| Unknown | No call samples in the last 30 minutes |

## Reliability & zero-charge failure protection

| Safeguard | How it works |
| --- | --- |
| Automatic retry & multi-route fallback | Transient upstream errors and timeouts are retried automatically; high-volume endpoints (including Xiaohongshu search/details and WeChat articles) fail over across backup routes. |
| $0.00 charged on failure | Bad parameters, platform errors, timeouts and missing objects are refunded immediately with `charged: false`. |
| 24h idempotency & spend caps | Retries sharing an `Idempotency-Key` are never double-billed; pair with per-key spend caps and `X-Max-Price`. |

Machine-readable live feed: `GET https://api.feedmcp.com/v1/catalog/status` (free, no API key).

## Questions

### How stable are FeedMCP endpoints for Xiaohongshu, WeChat, Douyin and global platforms?

This page updates every 10 minutes from the last 30 minutes of real calls across all 21 platforms and 194 endpoints, and exposes a free unauthenticated JSON feed at `GET https://api.feedmcp.com/v1/catalog/status`. Transient platform errors are retried automatically with multi-route fallback on high-volume endpoints.

### Are failed or timed-out calls charged during a platform hiccup?

Never — failed calls cost $0.00. On platform errors, timeouts, missing objects or service faults, any held credit is refunded immediately and the response explicitly returns `charged: false` with a `retry` hint.

### Can scripts or AI agents check platform status before making paid calls?

Query `GET https://api.feedmcp.com/v1/catalog/status` (free, no key) and inspect each platform's `state` (`normal`, `degraded`, `down`, `unknown`) and `checked_at` timestamp. Combine with `Idempotency-Key` and `X-Max-Price` for safe automated retries.

---

HTML version: https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site

---

> Live page: [https://feedmcp.com/status/](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
