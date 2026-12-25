---
title: "Instagram Reels & TikTok Shop API in Python (2026): AI Transcripts, Hashtags & Verified Buyer Reviews | FeedMCP"
description: "Commercial Python workflow for Instagram Reels & TikTok (+ TikTok Shop): search public Reels ($0.006), regional TikTok videos ($0.003), AI transcripts ($0.006), and verified Shop reviews ($0.006)."
canonical: "https://feedmcp.com/guides/instagram-tiktok-shop-reels-python/"
---
[Guides](../guides.md)


# Instagram Reels & TikTok Shop API in Python (2026): AI Transcripts, Hashtags & Verified Buyer Reviews

DTC brands, e-commerce agencies, and creative strategists hit two official walls: Instagram Graph API requires OAuth grants from every creator you want to track, and TikTok's Research API forbids commercial use. This Python guide combines **public Instagram Reels search + AI transcription**, **regional TikTok video discovery + transcripts**, and **TikTok Shop product & verified buyer review extraction**—all public-only, commercial-safe, and pay-per-call from `$0.003`. Compare options in our [Instagram Public Data API](https://feedmcp.com/compare/instagram-public-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) and [Commercial TikTok Data API](https://feedmcp.com/compare/tiktok-commercial-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) guides.

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [Instagram reels search](https://feedmcp.com/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/instagram/reels/search` | $0.006 |
| [Instagram transcript](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/instagram/posts/transcript/get` | $0.006 |
| [Instagram post comments](https://feedmcp.com/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/instagram/posts/comments/list` | $0.006 |
| [TikTok video search](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/tiktok/videos/search` | $0.003 |
| [TikTok transcript](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/tiktok/videos/transcript/get` | $0.006 |
| [TikTok Shop product search](https://feedmcp.com/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/tiktok/shop/products/search` | $0.006 |
| [TikTok Shop product reviews](https://feedmcp.com/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/tiktok/shop/products/reviews/list` | $0.006 |

## Steps

### 1. Discover top public Instagram Reels and regional TikTok videos

Call `/v1/instagram/reels/search` ($0.006/call) and `/v1/tiktok/videos/search` ($0.003/call, `region="US"`) to shortlist high-engagement UGC creatives without creator OAuth.

### 2. Extract spoken scripts (native captions + 2-minute AI transcription)

Call `/v1/instagram/posts/transcript/get` and `/v1/tiktok/videos/transcript/get` ($0.006/call each); videos up to 2 minutes without native captions automatically use AI speech-to-text.

### 3. Cross-check TikTok Shop products and verified buyer reviews

Call `/v1/tiktok/shop/products/search` and `/v1/tiktok/shop/products/reviews/list` ($0.006/call each) to turn recurring buyer complaints into new ad hooks.

## Complete code

```python
import os, uuid, requests

API = "https://api.feedmcp.com"
KEY = os.environ["FEEDMCP_API_KEY"]

def fetch(path: str, params: dict, max_price: str):
    r = requests.get(
        f"{API}{path}",
        params=params,
        headers={
            "Authorization": f"Bearer {KEY}",
            "X-Max-Price": max_price,
            "Idempotency-Key": str(uuid.uuid4()),
        },
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]

# 1. Search public Instagram Reels ($0.006) & transcribe top Reel ($0.006, AI fallback <= 2 min)
reels = fetch("/v1/instagram/reels/search", {"keyword": "led face mask"}, max_price="0.006")["items"]
if reels:
    reel_script = fetch("/v1/instagram/posts/transcript/get", {"url": reels[0]["url"]}, max_price="0.006")["item"]
    print("Top Reel hook:", (reel_script.get("text") or "")[:140])

# 2. Search US TikTok videos ($0.003) & transcribe top video ($0.006)
tt_videos = fetch("/v1/tiktok/videos/search", {"keyword": "led face mask", "region": "US", "time": "month"}, max_price="0.003")["items"]
if tt_videos:
    tt_script = fetch("/v1/tiktok/videos/transcript/get", {"url": tt_videos[0]["url"]}, max_price="0.006")["item"]
    print("Top TikTok hook:", (tt_script.get("text") or "")[:140])

# 3. Search TikTok Shop products ($0.006) & pull verified buyer reviews ($0.006)
products = fetch("/v1/tiktok/shop/products/search", {"keyword": "led face mask", "country": "US"}, max_price="0.006")["items"]
if products:
    reviews = fetch("/v1/tiktok/shop/products/reviews/list", {"id": products[0]["id"], "country": "US"}, max_price="0.006")["items"]
    print(f"TikTok Shop '{products[0].get('title', '')[:45]}': {len(reviews)} buyer reviews fetched")
```

> **Prefer an SDK, MCP or Agent Skill?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) or TypeScript SDK (`npm install feedmcp`), connect the [4-tool OAuth MCP server](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) ([GitHub setup](https://github.com/FeedMCP/social-media-mcp)), install our [Agent Skills on skills.sh](https://skills.sh/feedmcp/skills), or inspect the [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json).

## Cost estimate

At base rates, one sample run costs about **$0.033**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

## Questions

### How much does it cost to run this guide?

At base rates, one sample run costs about **$0.033**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

### Do I need creator OAuth permissions to search Instagram Reels or pull comments?

No. FeedMCP accesses publicly visible Instagram Reels, hashtag feeds, profiles, and comments/replies without requiring OAuth grants from the creators or brands you monitor.

### Is commercial SaaS and agency usage allowed for TikTok data?

Yes. Unlike TikTok's academic-only Research API, FeedMCP's public-data endpoints are commercial-safe for agencies, DTC brands, and SaaS analytics under our [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

### Can I do this without writing code?

Yes. Connect the [FeedMCP hosted MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) (`https://api.feedmcp.com/mcp`) in ChatGPT, Claude (OAuth 2.1 sign-in, no API key), Cursor or Codex and run the same workflow in plain English.

## More guides

- [YouTube Data API in Python (2026): Bypass the 100-Search Quota Wall, Pull Transcripts & Nested Replies](https://feedmcp.com/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [LinkedIn Public Data & Ad Library API in Python (2026): No Login, No Cookies, Commercial-Safe](https://feedmcp.com/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Reddit Data API in Python (2026): Self-Serve Keyword Search, Subreddit Rising Feeds & Comments](https://feedmcp.com/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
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

HTML version: https://feedmcp.com/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides

---

> Live page: [https://feedmcp.com/guides/instagram-tiktok-shop-reels-python/](https://feedmcp.com/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
