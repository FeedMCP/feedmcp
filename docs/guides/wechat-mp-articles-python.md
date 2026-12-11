---
title: "Python guide: fetch WeChat Official Account articles, stats and comments | FeedMCP"
description: "Monitor WeChat Official Accounts in Python—fetch article history, full text, read/like counts and comments without WeChat login."
canonical: "https://feedmcp.com/guides/wechat-mp-articles-python/"
---
[Guides](../guides.md)


# Python guide: fetch WeChat Official Account articles, stats and comments

Track competitor WeChat Official Accounts on a schedule—fetching new articles, read/like stats and comments with zero WeChat sessions to maintain.

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [WeChat account search](https://feedmcp.com/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/wechat/accounts/search` | $0.02 |
| [WeChat Official Account articles](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/wechat_mp/accounts/articles/list` | $0.02 |
| [WeChat article full text](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/wechat_mp/articles/get` | $0.02 |
| [WeChat article reads and engagement](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/wechat_mp/articles/stats` | $0.02 |
| [WeChat article comments](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/wechat_mp/articles/comments/list` | $0.02 |

## Steps

### 1. Locate the Official Account

Call `GET /v1/wechat/accounts/search` ($0.02) to find the account identifier.

### 2. List recent published articles

Call `GET /v1/wechat_mp/accounts/articles/list` ($0.02/page) to get article URLs and timestamps.

### 3. Fetch full text & stats for new URLs

Call `wechat_mp.articles.get` ($0.02) and `wechat_mp.articles.stats` ($0.02) only on newly seen articles.

## Complete code

```python
import os, requests

API = "https://api.feedmcp.com"
HEADERS = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}", "X-Max-Price": "0.02"}

article_url = "https://mp.weixin.qq.com/s/EXAMPLE_ARTICLE"
article = requests.get(f"{API}/v1/wechat_mp/articles/get", params={"url": article_url}, headers=HEADERS, timeout=30).json()
stats = requests.get(f"{API}/v1/wechat_mp/articles/stats", params={"url": article_url}, headers=HEADERS, timeout=30).json()

print("Title:", article["data"]["item"].get("title"))
print("Stats:", stats["data"]["item"])
```

> **Prefer an SDK or interactive playground?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) for `client.call()`, `client.paginate()` and cross-platform `client.search_posts()`, or inspect all 193 endpoints in [Apifox Docs (ZH)](https://feedmcp.apifox.cn) and the [GitHub single-page reference](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md).

## Cost estimate

Fetching full text plus read/like stats for one article costs **$0.04**; deleted articles return `not_found` at no charge.

## Questions

### How much does it cost to run this guide?

Fetching full text plus read/like stats for one article costs **$0.04**; deleted articles return `not_found` at no charge.

### Can I do this without writing code?

Yes. Connect the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) in ChatGPT, Claude (OAuth sign-in, no API key), Cursor or Cherry Studio and run the same workflow in plain language.

## More guides

- [Xiaohongshu (RedNote) API in Python (2026): No Cookies](https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Douyin Have an API? Python Guide to Search Videos, Views & Comments (2026)](https://feedmcp.com/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Bilibili Have an API? Python Guide for Video Search, Coins, Favorites & Comments (2026)](https://feedmcp.com/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Weibo Have an API? Python Guide for Real-Time Search, Comments & Hot Search (2026)](https://feedmcp.com/guides/weibo-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Zhihu Have an API? Python Guide to Search Q&As, Read Full Answers & Comments (2026)](https://feedmcp.com/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays](https://feedmcp.com/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Low-cost X (Twitter) monitoring with per-item pricing ($0.0003/item)](https://feedmcp.com/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Production guardrails for AI agents: spend caps, X-Max-Price & idempotency](https://feedmcp.com/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)](https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides

---

> Live page: [https://feedmcp.com/guides/wechat-mp-articles-python/](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
