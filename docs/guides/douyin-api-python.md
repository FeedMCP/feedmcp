---
title: "Python guide: Douyin trending, video comments and Xingtu creator rates | FeedMCP"
description: "Query Douyin trending topics, video comments and Xingtu creator rates in Python without a_bogus signing."
canonical: "https://feedmcp.com/guides/douyin-api-python/"
---
[Guides](../guides.md)


# Python guide: Douyin trending, video comments and Xingtu creator rates

Standard Douyin endpoints cost **$0.002/call**, Xingtu creator analytics **$0.004/call**, and rate cards **$0.04/call**. Here is a clean Python template covering all three.

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [Douyin trending list](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/trends/list` | $0.002 |
| [Douyin video comments](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/videos/comments/list` | $0.002 |
| [Douyin account search](https://feedmcp.com/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/users/search` | $0.002 |
| [Douyin account to Xingtu ID](https://feedmcp.com/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/xingtu/creators/lookup` | $0.002 |
| [Xingtu creator rates](https://feedmcp.com/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/xingtu/creators/rates/get` | $0.04 |

## Steps

### 1. Fetch live Douyin trends

Call `GET /v1/douyin/trends/list` ($0.002) for current trending topics.

### 2. Pull video comments

Call `GET /v1/douyin/videos/comments/list` ($0.002/page) for viewer feedback.

### 3. Resolve Xingtu ID and rates

Map a creator with `douyin.xingtu.creators.lookup` ($0.002), then query `douyin.xingtu.creators.rates.get` ($0.04).

## Complete code

```python
import os, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

trends = requests.get(f"{API}/v1/douyin/trends/list", headers={**AUTH, "X-Max-Price": "0.002"}, timeout=30).json()
for item in trends["data"]["items"][:5]:
    print(item["rank"], item["title"], item.get("score"))

# 查达人：先搜抖音用户拿 sec_uid，再换星图 ID
users = requests.get(
    f"{API}/v1/douyin/users/search",
    params={"query": "户外露营"},
    headers={**AUTH, "X-Max-Price": "0.002"},
    timeout=30,
).json()
first = users["data"]["items"][0]
print("Found creator:", first["name"], first["id"], "followers:", first.get("followers"))
```

## Cost estimate

Fetching trends plus searching creators costs **$0.004** total; looking up one creator's Xingtu rate card adds **$0.04**.

## Questions

### How much does it cost to run this guide?

Fetching trends plus searching creators costs **$0.004** total; looking up one creator's Xingtu rate card adds **$0.04**.

### Can I do this without writing code?

Yes. Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) in Claude, Cursor or Cherry Studio and run the same workflow in plain language.

## More guides

- [Xiaohongshu (RedNote) API in Python (2026): No Cookies](https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Low-cost X (Twitter) monitoring with per-item pricing ($0.0003/item)](https://feedmcp.com/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Production guardrails for AI agents: spend caps, X-Max-Price & idempotency](https://feedmcp.com/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides

---

> Live page: [https://feedmcp.com/guides/douyin-api-python/](https://feedmcp.com/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
