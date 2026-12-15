---
title: "Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026) | FeedMCP"
description: "Build a unified influencer screening table across Douyin Xingtu and Xiaohongshu PGY with one REST API: search by keyword, pull follower counts, rate cards, engagement metrics and audience demographics."
canonical: "https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/"
---
[Guides](../guides.md)


# Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)

In-house influencer tools for beauty and consumer brands struggle to unify Douyin Xingtu and Xiaohongshu PGY data. FeedMCP exposes **12 Xingtu endpoints (`$0.002–$0.04`) and 15 PGY endpoints (`$0.04`)** behind one API key and 4 normalized schemas (`Creator`, `Rate`, `Stats`, `Breakdown`) — search by category keyword, compare followers and rate cards, inspect engagement rates and fetch audience age/gender/region breakdowns. See [all 27 Creator Marketing endpoints](https://feedmcp.com/roles/creators/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [Xingtu creator search](https://feedmcp.com/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/xingtu/creators/search` | $0.004 |
| [Xingtu creator rates](https://feedmcp.com/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/xingtu/creators/rates/get` | $0.04 |
| [Xingtu creator performance](https://feedmcp.com/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/xingtu/creators/metrics` | $0.004 |
| [Xingtu creator follower profile](https://feedmcp.com/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/xingtu/creators/followers/get` | $0.004 |
| [PGY blogger search](https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/xiaohongshu/pgy/creators/search` | $0.04 |
| [PGY blogger overview](https://feedmcp.com/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/xiaohongshu/pgy/creators/metrics` | $0.04 |
| [PGY blogger note performance](https://feedmcp.com/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/xiaohongshu/pgy/creators/performance` | $0.04 |
| [PGY blogger follower profile](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/xiaohongshu/pgy/creators/followers/get` | $0.04 |

## Steps

### 1. Search creators by category content keywords on both platforms

Call `douyin.xingtu.creators.search` (`$0.004`, `by=content` with optional follower bounds) and `xiaohongshu.pgy.creators.search` (`$0.04`, `by=content`, 20 creators/page with followers, rates & median engagement).

### 2. Fetch rate cards and engagement metrics per candidate

Call `douyin.xingtu.creators.rates.get` (`$0.04`) and `douyin.xingtu.creators.metrics` (`$0.004`) on Douyin, plus `xiaohongshu.pgy.creators.performance` (`$0.04`) on Xiaohongshu.

### 3. Pull unified audience demographics into one screening CSV

Call `douyin.xingtu.creators.followers.get` (`$0.004`) and `xiaohongshu.pgy.creators.followers.get` (`$0.04`) for unified `Breakdown` gender, age, city tier and TGI distributions.

## Complete code

```python
import csv, os, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def screen_creators(keyword: str = "敏感肌防晒", top_n: int = 3):
    rows = []

    # 1. 抖音星图按内容关键词找达人（$0.004）
    xt_list = requests.get(
        f"{API}/v1/douyin/xingtu/creators/search",
        params={"keyword": keyword, "by": "content", "followers_min": 50000, "followers_max": 500000},
        headers={**AUTH, "X-Max-Price": "0.004"},
        timeout=30,
    ).json()["data"]["items"]

    for c in xt_list[:top_n]:
        cid = c["id"]
        rates = requests.get(f"{API}/v1/douyin/xingtu/creators/rates/get", params={"id": cid}, headers={**AUTH, "X-Max-Price": "0.04"}, timeout=30).json()["data"]
        metrics = requests.get(f"{API}/v1/douyin/xingtu/creators/metrics", params={"id": cid}, headers={**AUTH, "X-Max-Price": "0.004"}, timeout=30).json()["data"]
        audience = requests.get(f"{API}/v1/douyin/xingtu/creators/followers/get", params={"id": cid}, headers={**AUTH, "X-Max-Price": "0.004"}, timeout=30).json()["data"]
        rows.append({"platform": "douyin_xingtu", "id": cid, "name": c.get("name"), "followers": c.get("followers"), "rates": rates, "metrics": metrics, "audience": audience})

    # 2. 小红书蒲公英按内容关键词找博主（$0.04，搜索结果已含基础报价与互动中位数）
    pgy_list = requests.get(
        f"{API}/v1/xiaohongshu/pgy/creators/search",
        params={"keyword": keyword, "by": "content"},
        headers={**AUTH, "X-Max-Price": "0.04"},
        timeout=30,
    ).json()["data"]["items"]

    for c in pgy_list[:top_n]:
        cid = c["id"]
        perf = requests.get(f"{API}/v1/xiaohongshu/pgy/creators/performance", params={"id": cid}, headers={**AUTH, "X-Max-Price": "0.04"}, timeout=30).json()["data"]
        audience = requests.get(f"{API}/v1/xiaohongshu/pgy/creators/followers/get", params={"id": cid}, headers={**AUTH, "X-Max-Price": "0.04"}, timeout=30).json()["data"]
        rows.append({"platform": "xiaohongshu_pgy", "id": cid, "name": c.get("name"), "followers": c.get("followers"), "rates": c.get("rates"), "metrics": perf, "audience": audience})

    with open("达人双平台筛选表.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["platform", "id", "name", "followers", "rates", "metrics", "audience"])
        w.writeheader()
        w.writerows(rows)
    print(f"Exported {len(rows)} creators to 达人双平台筛选表.csv")

if __name__ == "__main__":
    screen_creators("敏感肌防晒", top_n=3)
```

> **Prefer an SDK, MCP or Agent Skill?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) or TypeScript SDK (`npm install feedmcp`), connect the [4-tool OAuth MCP server](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) ([GitHub setup](https://github.com/FeedMCP/social-media-mcp)), install our [Agent Skills on skills.sh](https://skills.sh/feedmcp/skills), or inspect the [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json).

## Cost estimate

Initial discovery across both platforms costs **$0.044** (Xingtu search `$0.004` + PGY search `$0.04`); deep vetting (rates + engagement + follower demographics) costs **$0.048 per Douyin creator** and **$0.08 per Xiaohongshu creator**.

## Creator vetting cost breakdown

| Stage | Endpoints | Unit cost | 20 creators total |
| --- | --- | --- | --- |
| Xingtu search by keyword & follower range | `douyin.xingtu.creators.search` | **$0.004 / page** | $0.004 |
| Xingtu rate card + metrics + follower profile | `rates.get` + `metrics` + `followers.get` | **$0.048 / creator** | **$0.96** |
| PGY search (20 creators/page, rates included) | `xiaohongshu.pgy.creators.search` | **$0.04 / page** | $0.04 |
| PGY performance + follower demographics | `performance` + `followers.get` | **$0.08 / creator** | **$1.60** |

## Questions

### How much does it cost to run this guide?

Initial discovery across both platforms costs **$0.044** (Xingtu search `$0.004` + PGY search `$0.04`); deep vetting (rates + engagement + follower demographics) costs **$0.048 per Douyin creator** and **$0.08 per Xiaohongshu creator**.

### What if I only have a regular Douyin `sec_uid` instead of a Xingtu ID?

Call `douyin.xingtu.creators.lookup` ($0.002) first to resolve the Xingtu creator ID, then query rates, metrics and audience breakdowns.

### Can I check Xiaohongshu follower quality and past sponsored notes?

Yes. Use `xiaohongshu.pgy.creators.followers.metrics`, `followers.history` and `creators.notes.list` ($0.04 each).

### Can I do this without writing code?

Yes. Connect the [FeedMCP hosted MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) (`https://api.feedmcp.com/mcp`) in ChatGPT, Claude (OAuth 2.1 sign-in, no API key), Cursor or Codex and run the same workflow in plain English.

## More guides

- [YouTube Data API in Python (2026): Bypass the 100-Search Quota Wall, Pull Transcripts & Nested Replies](https://feedmcp.com/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [LinkedIn Public Data & Ad Library API in Python (2026): No Login, No Cookies, Commercial-Safe](https://feedmcp.com/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Reddit Data API in Python (2026): Self-Serve Keyword Search, Subreddit Rising Feeds & Comments](https://feedmcp.com/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Instagram Reels & TikTok Shop API in Python (2026): AI Transcripts, Hashtags & Verified Buyer Reviews](https://feedmcp.com/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Low-cost X (Twitter) monitoring with per-item pricing ($0.0003/item)](https://feedmcp.com/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Production guardrails for AI agents: spend caps, X-Max-Price & idempotency](https://feedmcp.com/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Xiaohongshu (RedNote) API in Python (2026): No Cookies](https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Douyin Have an API? Python Guide to Search Videos, Views & Comments (2026)](https://feedmcp.com/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Bilibili Have an API? Python Guide for Video Search, Coins, Favorites & Comments (2026)](https://feedmcp.com/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Weibo Have an API? Python Guide for Real-Time Search, Comments & Hot Search (2026)](https://feedmcp.com/guides/weibo-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Zhihu Have an API? Python Guide to Search Q&As, Read Full Answers & Comments (2026)](https://feedmcp.com/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays](https://feedmcp.com/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)](https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides

---

> Live page: [https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
