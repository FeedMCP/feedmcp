---
title: "YouTube Data API in Python (2026): Bypass the 100-Search Quota Wall, Pull Transcripts & Nested Replies | FeedMCP"
description: "Runnable Python guide to bypass YouTube Data API 10,000-unit quota limits: search videos ($0.003), pull timed public transcripts ($0.006) and paginate comments & nested replies. Failures free."
canonical: "https://feedmcp.com/guides/youtube-api-python-transcripts-comments/"
---
[Guides](../guides.md)


# YouTube Data API in Python (2026): Bypass the 100-Search Quota Wall, Pull Transcripts & Nested Replies

The official YouTube Data API v3 caps default projects at 10,000 units/day—and a single `search.list` burns 100 units (just 100 searches/day)—while blocking third-party caption downloads via `captions.download`. This guide shows under 45 lines of Python using FeedMCP to search public videos ($0.003/call), extract timed transcripts ($0.006/call), and paginate comments plus nested replies ($0.003/page) with `X-Max-Price` guardrails and `$0.00` on failures. See all [8 YouTube endpoints](https://feedmcp.com/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) and our [YouTube Data API alternatives guide](https://feedmcp.com/compare/youtube-data-api-alternatives/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [YouTube video search](https://feedmcp.com/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/youtube/videos/search` | $0.003 |
| [YouTube video](https://feedmcp.com/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/youtube/videos/get` | $0.003 |
| [YouTube transcript](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/youtube/videos/transcript/get` | $0.006 |
| [YouTube video comments](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/youtube/videos/comments/list` | $0.003 |
| [YouTube comment replies](https://feedmcp.com/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/youtube/videos/comments/replies/list` | $0.003 |

## Steps

### 1. Export your spend-capped API key

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) for $0.10 free trial credit (50 YouTube search/comment calls, no card) and run `export FEEDMCP_API_KEY="fmk_live_…"`.

### 2. Search videos without the 100/day quota wall

Call `GET /v1/youtube/videos/search` ($0.003/call) with `keyword`, `time`, `country`, and `language` to rank relevant videos by views and recency.

### 3. Extract timed transcripts and nested comment replies

Call `GET /v1/youtube/videos/transcript/get` ($0.006/call; `$0.00` if no captions exist), then paginate `comments/list` and `comments/replies/list` ($0.003/page) to mine viewer objections.

## Complete code

```python
import os, uuid, requests

API = "https://api.feedmcp.com"
KEY = os.environ["FEEDMCP_API_KEY"]

def call_yt(path: str, params: dict, max_price: str):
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
    return r.json()

# 1. Search YouTube videos ($0.003/call — no 100-unit quota burn)
videos = call_yt("/v1/youtube/videos/search", {
    "keyword": "mcp server tutorial",
    "time": "month",
    "country": "US",
    "language": "en",
}, max_price="0.003")["data"]["items"]

for v in videos[:3]:
    vid = v["id"]
    # 2. Extract timed public transcript ($0.006/call; $0.00 if no captions)
    tr = call_yt("/v1/youtube/videos/transcript/get", {"id": vid, "language": "en"}, max_price="0.006")
    text = (tr.get("data") or {}).get("item", {}).get("text", "")
    # 3. Fetch top comments ($0.003/call) and optional nested replies via reply token
    comments = call_yt("/v1/youtube/videos/comments/list", {"id": vid, "sort": "top"}, max_price="0.003")["data"]["items"]
    print(f"{v['title'][:60]} | transcript={len(text)} chars | comments={len(comments)}")
```

> **Prefer an SDK, MCP or Agent Skill?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) or TypeScript SDK (`npm install feedmcp`), connect the [4-tool OAuth MCP server](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) ([GitHub setup](https://github.com/FeedMCP/social-media-mcp)), install our [Agent Skills on skills.sh](https://skills.sh/feedmcp/skills), or inspect the [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json).

## Cost estimate

At base rates, one sample run costs about **$0.03**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

## Questions

### How much does it cost to run this guide?

At base rates, one sample run costs about **$0.03**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

### Am I charged if a YouTube video has no captions?

No. When a video has no public captions or is unavailable, `/v1/youtube/videos/transcript/get` returns `charged: false` ($0.00).

### Does this require a YouTube Data API key or Google OAuth consent screen?

No. FeedMCP handles public data retrieval over HTTPS or hosted OAuth 2.1 MCP (`https://api.feedmcp.com/mcp`) with zero Google Cloud quota review.

### Can I do this without writing code?

Yes. Connect the [FeedMCP hosted MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) (`https://api.feedmcp.com/mcp`) in ChatGPT, Claude (OAuth 2.1 sign-in, no API key), Cursor or Codex and run the same workflow in plain English.

## More guides

- [LinkedIn Public Data & Ad Library API in Python (2026): No Login, No Cookies, Commercial-Safe](https://feedmcp.com/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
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

HTML version: https://feedmcp.com/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides
