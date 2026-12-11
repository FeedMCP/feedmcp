---
title: "Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script | FeedMCP"
description: "Build an automated competitor ad tracker across Meta, Google, LinkedIn and TikTok Ad Libraries at $0.004 per call."
canonical: "https://feedmcp.com/guides/competitor-ad-library-monitor/"
---
[Guides](../guides.md)


# Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script

Growth teams can monitor active ad creatives across Meta, Google, LinkedIn and TikTok behind one unified `ad` schema at **$0.004 per call**.

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [Meta ad search](https://feedmcp.com/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/meta/ads/search` | $0.004 |
| [Meta advertiser ads](https://feedmcp.com/apis/meta/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/meta/advertisers/ads/list` | $0.004 |
| [Google advertiser ads](https://feedmcp.com/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/google/advertisers/ads/list` | $0.004 |
| [LinkedIn ad search](https://feedmcp.com/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/linkedin/ads/search` | $0.004 |
| [TikTok ad search](https://feedmcp.com/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/tiktok/ads/search` | $0.004 |

## Steps

### 1. Resolve competitor advertiser IDs

Use `meta.advertisers.search` and `google.advertisers.search` to lock in exact advertiser IDs.

### 2. Diff active ads weekly

Track newly launched ads and long-running winners (>30 days active) across all 4 libraries.

### 3. Transcribe winning video creatives

Call `meta.ads.transcript.get` ($0.006) on top Meta video ads to extract spoken hooks.

## Complete code

```python
import os, requests

API = "https://api.feedmcp.com"
HEADERS = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}", "X-Max-Price": "0.004"}

queries = [
    ("meta", "/v1/meta/ads/search", {"query": "notion"}),
    ("linkedin", "/v1/linkedin/ads/search", {"query": "notion"}),
    ("tiktok", "/v1/tiktok/ads/search", {"query": "notion"}),
]

for platform, path, params in queries:
    body = requests.get(API + path, params=params, headers=HEADERS, timeout=30).json()
    items = body.get("data", {}).get("items", [])
    print(f"[{platform}] fetched {len(items)} ads, cost=${body.get('meta', {}).get('billing', {}).get('amount')}")
```

> **Prefer an SDK or interactive playground?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) for `client.call()`, `client.paginate()` and cross-platform `client.search_posts()`, or inspect all 193 endpoints in [Apifox Docs (ZH)](https://feedmcp.apifox.cn) and the [GitHub single-page reference](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md).

## Cost estimate

Sweeping 3 platforms daily for a brand keyword costs under **$0.40/month**.

## Questions

### How much does it cost to run this guide?

Sweeping 3 platforms daily for a brand keyword costs under **$0.40/month**.

### Can I do this without writing code?

Yes. Connect the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) in ChatGPT, Claude (OAuth sign-in, no API key), Cursor or Cherry Studio and run the same workflow in plain language.

## More guides

- [Xiaohongshu (RedNote) API in Python (2026): No Cookies](https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Douyin Have an API? Python Guide to Search Videos, Views & Comments (2026)](https://feedmcp.com/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Bilibili Have an API? Python Guide for Video Search, Coins, Favorites & Comments (2026)](https://feedmcp.com/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Weibo Have an API? Python Guide for Real-Time Search, Comments & Hot Search (2026)](https://feedmcp.com/guides/weibo-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Zhihu Have an API? Python Guide to Search Q&As, Read Full Answers & Comments (2026)](https://feedmcp.com/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays](https://feedmcp.com/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Low-cost X (Twitter) monitoring with per-item pricing ($0.0003/item)](https://feedmcp.com/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Production guardrails for AI agents: spend caps, X-Max-Price & idempotency](https://feedmcp.com/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)](https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides

---

> Live page: [https://feedmcp.com/guides/competitor-ad-library-monitor/](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
