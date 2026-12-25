---
title: "LinkedIn Public Data & Ad Library API in Python (2026): No Login, No Cookies, Commercial-Safe | FeedMCP"
description: "Read public LinkedIn company pages, company posts, keyword post search and LinkedIn Ad Library creatives in Python ($0.006/call)—no LinkedIn login, cookies or browser automation."
canonical: "https://feedmcp.com/guides/linkedin-public-data-ad-library-python/"
---
[Guides](../guides.md)


# LinkedIn Public Data & Ad Library API in Python (2026): No Login, No Cookies, Commercial-Safe

Scraping behind a personal LinkedIn session cookie risks immediate account bans and breaks enterprise security reviews. FeedMCP reads **publicly visible pages and the public LinkedIn Ad Library only—no LinkedIn login, no cookies, and no browser automation required**. This Python guide monitors competitor company pages, recent company updates, public post mentions, and active LinkedIn ads at `$0.006/call`. Read our [public-data compliance architecture](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) and browse all [8 LinkedIn endpoints](https://feedmcp.com/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [LinkedIn company](https://feedmcp.com/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/linkedin/companies/get` | $0.006 |
| [LinkedIn company posts](https://feedmcp.com/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/linkedin/companies/posts/list` | $0.006 |
| [LinkedIn post search](https://feedmcp.com/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/linkedin/posts/search` | $0.006 |
| [LinkedIn ad search](https://feedmcp.com/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/linkedin/ads/search` | $0.006 |
| [LinkedIn video transcript](https://feedmcp.com/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/linkedin/posts/transcript/get` | $0.006 |

## Steps

### 1. Stay 100% public-only (zero LinkedIn login)

FeedMCP never asks for a LinkedIn login or `li_at` cookie. Company pages, company posts, and the LinkedIn Ad Library are fetched publicly; keyword post search queries a search-engine index of public LinkedIn posts. See [Public-Data Compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

### 2. Pull public company metadata and recent updates

Call `GET /v1/linkedin/companies/get` and `GET /v1/linkedin/companies/posts/list` ($0.006/call each) for headcount, description, and recent announcements.

### 3. Sweep active B2B creatives in the LinkedIn Ad Library

Call `GET /v1/linkedin/ads/search` ($0.006/call) filtered by `company` or `keyword` and `country` to inspect headlines, copy, media URLs, and paying entities.

## Complete code

```python
import os, uuid, requests

API = "https://api.feedmcp.com"
HEADERS = {
    "Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}",
    "X-Max-Price": "0.006",
}

def li_get(path: str, params: dict):
    r = requests.get(
        f"{API}{path}",
        params=params,
        headers={**HEADERS, "Idempotency-Key": str(uuid.uuid4())},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]

# 1. Public company profile & recent posts (no LinkedIn login or cookies)
company = li_get("/v1/linkedin/companies/get", {"id": "stripe"})["item"]
posts = li_get("/v1/linkedin/companies/posts/list", {"id": "stripe"})["items"]

# 2. Active creatives in the LinkedIn Ad Library ($0.006/call)
ads = li_get("/v1/linkedin/ads/search", {"company": "Stripe", "country": "US"})["items"]

# 3. Public LinkedIn posts mentioning a keyword ($0.006/call)
mentions = li_get("/v1/linkedin/posts/search", {"keyword": "usage-based billing", "time": "week"})["items"]

print(f"{company.get('name')}: {len(posts)} company posts | {len(ads)} active ads | {len(mentions)} keyword mentions")
```

> **Prefer an SDK, MCP or Agent Skill?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) or TypeScript SDK (`npm install feedmcp`), connect the [4-tool OAuth MCP server](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) ([GitHub setup](https://github.com/FeedMCP/social-media-mcp)), install our [Agent Skills on skills.sh](https://skills.sh/feedmcp/skills), or inspect the [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json).

## Cost estimate

At base rates, one sample run costs about **$0.024**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

## Questions

### How much does it cost to run this guide?

At base rates, one sample run costs about **$0.024**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

### Does FeedMCP require a LinkedIn login, account credentials, or li_at cookies?

Never. All requests run cloud-side against publicly visible pages and the public LinkedIn Ad Library—there is zero LinkedIn account or browser automation risk.

### How does LinkedIn keyword post search work without a login?

`/v1/linkedin/posts/search` queries a search-engine index of publicly indexed LinkedIn posts (with `time` filtering), while company pages, company posts, profiles, and the LinkedIn Ad Library read public LinkedIn endpoints directly.

### Can I use this inside a commercial B2B SaaS product or AI agent?

Yes. Commercial analytics, competitive intelligence, and AI agent workflows on public data are permitted under our [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) and [Acceptable Use Policy](https://feedmcp.com/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) (no personal contact scraping or people-search).

### Can I do this without writing code?

Yes. Connect the [FeedMCP hosted MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) (`https://api.feedmcp.com/mcp`) in ChatGPT, Claude (OAuth 2.1 sign-in, no API key), Cursor or Codex and run the same workflow in plain English.

## More guides

- [YouTube Data API in Python (2026): Bypass the 100-Search Quota Wall, Pull Transcripts & Nested Replies](https://feedmcp.com/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Reddit Data API in Python (2026): Self-Serve Keyword Search, Subreddit Rising Feeds & Comments](https://feedmcp.com/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Instagram Reels & TikTok Shop API in Python (2026): AI Transcripts, Hashtags & Verified Buyer Reviews](https://feedmcp.com/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Low-cost X (Twitter) monitoring with per-item pricing ($0.0005/item)](https://feedmcp.com/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Social Media Data API & MCP Cost Control for AI Agents: Per-Key Spend Caps, Failed Calls Free](https://feedmcp.com/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Xiaohongshu (RedNote) API in Python (2026): No Cookies](https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Douyin Have an API? Python Guide to Search Videos, Views & Comments (2026)](https://feedmcp.com/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Bilibili Have an API? Python Guide for Video Search, Coins, Favorites & Comments (2026)](https://feedmcp.com/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Weibo Have an API? Python Guide for Real-Time Search, Comments & Hot Search (2026)](https://feedmcp.com/guides/weibo-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Zhihu Have an API? Python Guide to Search Q&As, Read Full Answers & Comments (2026)](https://feedmcp.com/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays](https://feedmcp.com/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)](https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides

---

> Live page: [https://feedmcp.com/guides/linkedin-public-data-ad-library-python/](https://feedmcp.com/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
