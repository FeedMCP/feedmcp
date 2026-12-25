---
title: "Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026) | FeedMCP"
description: "Automate daily e-commerce product discovery across Douyin (Ocean Engine Index) and Xiaohongshu (PGY keyword trends + viral notes) with one API key, runnable Python script and monthly budget breakdown."
canonical: "https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/"
---
[Guides](../guides.md)


# Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)

E-commerce merchandising teams need automated daily pipelines combining keyword heat curves with viral content metrics across both Douyin and Xiaohongshu. With one FeedMCP API key you can query **Douyin Ocean Engine Index (`$0.01` daily history, `$0.003` related keywords & rising videos) alongside Xiaohongshu PGY (`$0.06` keyword history/metrics, trending notes & search)** in one unified schema, with `$0.00` charged on failure. See [Douyin APIs](https://feedmcp.com/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides), [Xiaohongshu APIs](https://feedmcp.com/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) and [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [Douyin keyword index](https://feedmcp.com/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/index/keywords/history` | $0.01 |
| [Douyin related keywords](https://feedmcp.com/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/index/keywords/related` | $0.003 |
| [Douyin high-index videos](https://feedmcp.com/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/index/videos/search` | $0.003 |
| [Douyin video search](https://feedmcp.com/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/videos/search` | $0.03 |
| [PGY keyword daily index](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/xiaohongshu/pgy/keywords/history` | $0.06 |
| [PGY related keywords](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/xiaohongshu/pgy/keywords/related` | $0.06 |
| [Xiaohongshu note search](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/xiaohongshu/notes/search` | $0.04 ($0.05 / $0.07 / $0.09 / $0.10 / $0.12 on automatic fallback) |
| [Douyin trending list](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/trends/list` | $0.003 |

## Steps

### 1. Define your category seed keywords

Maintain a list of candidate product keywords and set `FEEDMCP_API_KEY` (`$0.10` free credit on sign-up, `$10` min top-up, no subscription).

### 2. Fetch daily keyword heat curves and rising related terms on both platforms

Call `douyin.index.keywords.history` (`$0.01`) + `douyin.index.keywords.related` (`$0.003`) for Douyin, and `xiaohongshu.pgy.keywords.history` (`$0.06`) + `related` (`$0.06`) for Xiaohongshu.

### 3. Pull viral videos and notes with unified engagement metrics

Query `douyin.index.videos.search` (`$0.003`, supports `low_fans_hit`) or `douyin.videos.search` (`$0.03`), plus `xiaohongshu.notes.search` (`$0.04`, `sort=likes&time=week`) into one merged CSV.

## Complete code

```python
import csv, os, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def daily_keyword_report(keyword: str):
    # 1. 抖音巨量算数：每日热度指数 + 低粉爆款视频（$0.01 + $0.003）
    dy_hist = requests.get(
        f"{API}/v1/douyin/index/keywords/history",
        params={"keywords": keyword},
        headers={**AUTH, "X-Max-Price": "0.01"},
        timeout=30,
    ).json()["data"]
    dy_hits = requests.get(
        f"{API}/v1/douyin/index/videos/search",
        params={"keyword": keyword, "time": "7d", "type": "low_fans_hit", "limit": 10},
        headers={**AUTH, "X-Max-Price": "0.003"},
        timeout=30,
    ).json()["data"]["items"]

    # 2. 小红书蒲公英关键词每日指数 + 近 7 天高赞笔记（$0.06 + $0.06）
    xhs_hist = requests.get(
        f"{API}/v1/xiaohongshu/pgy/keywords/history",
        params={"keyword": keyword},
        headers={**AUTH, "X-Max-Price": "0.06"},
        timeout=30,
    ).json()["data"]
    xhs_hits = requests.get(
        f"{API}/v1/xiaohongshu/notes/search",
        params={"keyword": keyword, "sort": "likes", "time": "week"},
        headers={**AUTH, "X-Max-Price": "0.04"},
        timeout=30,
    ).json()["data"]["items"]

    # 3. 统一字段写入同一张双平台爆款选品 CSV
    with open(f"选品日报_{keyword}.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["platform", "id", "title", "author", "likes", "favorites", "comments", "url"])
        for item in [*dy_hits[:10], *xhs_hits[:10]]:
            m = item.get("metrics") or {}
            w.writerow([
                item["platform"], item["id"], item.get("title") or (item.get("text") or "")[:50],
                (item.get("author") or {}).get("name"), m.get("likes"), m.get("favorites"), m.get("comments"), item.get("url"),
            ])
    return dy_hist, xhs_hist, len(dy_hits), len(xhs_hits)

if __name__ == "__main__":
    _, _, dy_n, xhs_n = daily_keyword_report("敏感肌防晒")
    print(f"Exported {dy_n} Douyin + {xhs_n} Xiaohongshu viral posts")
```

> **Prefer an SDK, MCP or Agent Skill?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) or TypeScript SDK (`npm install feedmcp`), connect the [4-tool OAuth MCP server](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) ([GitHub setup](https://github.com/FeedMCP/social-media-mcp)), install our [Agent Skills on skills.sh](https://skills.sh/feedmcp/skills), or inspect the [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json).

## Cost estimate

At base rates, one sample run costs about **$0.113**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

## Monthly e-commerce monitoring budget

| Plan | Endpoints | Daily cost | 30-day estimate |
| --- | --- | --- | --- |
| 20 keywords on Douyin Ocean Engine Index + low-fan viral hits | `index.keywords.history` + `index.videos.search` | **$0.26 / day** | **$7.8 / mo** |
| 5 core categories daily across Douyin + Xiaohongshu | Ocean Engine + PGY index + viral search | **$0.565 / day** | **$16.95 / mo** |
| Weekly related long-tail expansion for 10 rising terms | `index.keywords.related` + `pgy.keywords.related` | **$0.63 / wk** | **$2.52 / mo** |

## Questions

### How much does it cost to run this guide?

At base rates, one sample run costs about **$0.113**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

### Can I filter for low-follower viral hits on Douyin and trending notes on Xiaohongshu?

Yes. `douyin.index.videos.search` ($0.003) supports `type=low_fans_hit` and `high_completion`, while Xiaohongshu offers `xiaohongshu.pgy.notes.trending` and `xiaohongshu.notes.search` (`sort=likes&time=week`).

### Do both platforms share the same response fields?

Yes. Both return normalized `Post` objects with identical `author` and `metrics` fields so one parser merges both platforms into a single table.

### Can I do this without writing code?

Yes. Connect the [FeedMCP hosted MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) (`https://api.feedmcp.com/mcp`) in ChatGPT, Claude (OAuth 2.1 sign-in, no API key), Cursor or Codex and run the same workflow in plain English.

## More guides

- [YouTube Data API in Python (2026): Bypass the 100-Search Quota Wall, Pull Transcripts & Nested Replies](https://feedmcp.com/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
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
- [Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides

---

> Live page: [https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/](https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
