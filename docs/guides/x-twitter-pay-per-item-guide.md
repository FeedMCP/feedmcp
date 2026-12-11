---
title: "Low-cost X (Twitter) monitoring with per-item pricing ($0.0003/item) | FeedMCP"
description: "Build an affordable X monitoring pipeline using FeedMCP's $0.0003/item pricing on quotes, mentions, threads and user search."
canonical: "https://feedmcp.com/guides/x-twitter-pay-per-item-guide/"
---
[Guides](../guides.md)


# Low-cost X (Twitter) monitoring with per-item pricing ($0.0003/item)

FeedMCP prices X quotes, mentions and full threads at **$0.0003 per item** (and user search at **$0.0004 per item**), with automatic refund of unused pre-authorized cap funds immediately after every call.

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [X post quotes](https://feedmcp.com/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/x/posts/quotes/list` | $0.0003 per item ($0.0003–0.006 a call) |
| [X user mentions](https://feedmcp.com/apis/x/users/mentions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/x/users/mentions/list` | $0.0003 per item ($0.0003–0.006 a call) |
| [X thread](https://feedmcp.com/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/x/posts/thread/list` | $0.0003 per item ($0.0003–0.015 a call) |
| [X account search](https://feedmcp.com/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/x/users/search` | $0.0004 per item ($0.0004–0.008 a call) |
| [X article](https://feedmcp.com/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/x/posts/article/get` | $0.002 |

## Steps

### 1. Understand cap hold & instant settlement

Each per-item call holds the per-call cap, settles strictly on actual items returned, and returns the remainder immediately.

### 2. Set `X-Max-Price` against the per-call cap

For example, pass `X-Max-Price: 0.006` for quotes/mentions or `0.015` for full threads.

### 3. Inspect `meta.billing`

Each response reports `unit: "item"`, exact `items` count and final USD `amount`.

## Complete code

```bash
# 抓取一条 X 推文的完整对话串（$0.0003/条，单次上限 $0.015）
curl "https://api.feedmcp.com/v1/x/posts/thread/list?id=1937965171194167625" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.015"

# 读取一篇 X 长文全文（固定 $0.002/次）
curl "https://api.feedmcp.com/v1/x/posts/article/get?id=1937965171194167625" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.002"
```

> **Prefer an SDK or interactive playground?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) for `client.call()`, `client.paginate()` and cross-platform `client.search_posts()`, or inspect all 193 endpoints in [Apifox Docs (ZH)](https://feedmcp.apifox.cn) and the [GitHub single-page reference](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md).

## Cost estimate

A post with 3 quotes costs just **$0.0009**—orders of magnitude cheaper than fixed monthly X API tiers for bursty workloads.

## Questions

### How much does it cost to run this guide?

A post with 3 quotes costs just **$0.0009**—orders of magnitude cheaper than fixed monthly X API tiers for bursty workloads.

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
- [Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Production guardrails for AI agents: spend caps, X-Max-Price & idempotency](https://feedmcp.com/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)](https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides

---

> Live page: [https://feedmcp.com/guides/x-twitter-pay-per-item-guide/](https://feedmcp.com/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
