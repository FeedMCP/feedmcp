---
title: "Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026) | FeedMCP"
description: "For consumer equity research and PR teams: batch-track brand share of voice, comment sentiment inputs and WeChat Index curves across Xiaohongshu, Weibo and WeChat Official Accounts with one API key."
canonical: "https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/"
---
[Guides](../guides.md)


# Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)

Consumer equity analysts and brand teams track four signals together: **Xiaohongshu notes & comments, Weibo live mentions, WeChat Official Account articles & reads, and WeChat Index historical curves**. FeedMCP unifies all four behind one pay-per-call API key with `$0.00` charged on failures and zero enterprise seat fees. See [WeChat Index API](https://feedmcp.com/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides), [Social Listening API](https://feedmcp.com/social-listening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) and [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [WeChat Index](https://feedmcp.com/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/wechat/index/history` | $0.22 |
| [Xiaohongshu note search](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/xiaohongshu/notes/search` | $0.04 ($0.05 / $0.07 / $0.09 / $0.10 / $0.12 on automatic fallback) |
| [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/xiaohongshu/notes/comments/list` | $0.03 ($0.07 / $0.10 on automatic fallback) |
| [Weibo realtime search](https://feedmcp.com/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/weibo/posts/search` | $0.003 |
| [Weibo post comments](https://feedmcp.com/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/weibo/posts/comments/list` | $0.003 |
| [WeChat article search](https://feedmcp.com/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/wechat_mp/articles/search` | $0.03 ($0.11 on automatic fallback) |
| [WeChat article reads and engagement](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/wechat_mp/articles/stats` | $0.03 ($0.05 on automatic fallback) |
| [WeChat article comments](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/wechat_mp/articles/comments/list` | $0.03 |

## Steps

### 1. Fix your brand watchlist and time window

Track 3–10 consumer brands with consistent weekly windows and sorting so week-over-week trends stay comparable.

### 2. Pull weekly posts and comments across Xiaohongshu, Weibo and WeChat MP

Query `xiaohongshu.notes.search` (`$0.04`, `time=week`), `weibo.posts.search` (`$0.003`) and `wechat_mp.articles.search` (`$0.03`, `time=week`), then pull comments and article stats (`$0.03`) for sentiment scoring.

### 3. Attach WeChat Index history as an independent trend series

Query `GET /v1/wechat/index/history` (`$0.22`) per brand and export a structured weekly research dataset.

## Complete code

```python
import json, os, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def track_brand_week(brand: str):
    xhs = requests.get(
        f"{API}/v1/xiaohongshu/notes/search",
        params={"keyword": brand, "sort": "latest", "time": "week"},
        headers={**AUTH, "X-Max-Price": "0.04"},
        timeout=30,
    ).json()["data"]["items"]

    wb = requests.get(
        f"{API}/v1/weibo/posts/search",
        params={"keyword": brand},
        headers={**AUTH, "X-Max-Price": "0.003"},
        timeout=30,
    ).json()["data"]["items"]

    mp = requests.get(
        f"{API}/v1/wechat_mp/articles/search",
        params={"keyword": brand, "sort": "latest", "time": "week"},
        headers={**AUTH, "X-Max-Price": "0.03"},
        timeout=30,
    ).json()["data"]["items"]

    wx_index = requests.get(
        f"{API}/v1/wechat/index/history",
        params={"keyword": brand},
        headers={**AUTH, "X-Max-Price": "0.22"},
        timeout=30,
    ).json()["data"]

    # 对小红书首篇高互动笔记顺手抓 1 页评论做口碑抽样（$0.03）
    sample_comments = []
    if xhs:
        c_res = requests.get(
            f"{API}/v1/xiaohongshu/notes/comments/list",
            params={"id": xhs[0]["id"]},
            headers={**AUTH, "X-Max-Price": "0.03"},
            timeout=30,
        ).json()
        sample_comments = (c_res.get("data") or {}).get("items") or []

    return {
        "brand": brand,
        "weekly_sample_counts": {"xiaohongshu": len(xhs), "weibo": len(wb), "wechat_mp": len(mp)},
        "wechat_index": wx_index,
        "sample_comments_count": len(sample_comments),
    }

if __name__ == "__main__":
    report = [track_brand_week(b) for b in ["霸王茶姬", "喜茶"]]
    with open("brand_weekly_sov.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print("Saved brand_weekly_sov.json")
```

> **Prefer an SDK, MCP or Agent Skill?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) or TypeScript SDK (`npm install feedmcp`), connect the [4-tool OAuth MCP server](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) ([GitHub setup](https://github.com/FeedMCP/social-media-mcp)), install our [Agent Skills on skills.sh](https://skills.sh/feedmcp/skills), or inspect the [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json).

## Cost estimate

At base rates, one sample run costs about **$0.323**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

## Weekly brand tracking budget

| Scope | Per-brand endpoints | Weekly | Monthly (4 wks) |
| --- | --- | --- | --- |
| 5 consumer brands: 3-platform search + WeChat Index | Search ×3 + `wechat.index.history` | **$1.465 / wk** | **$5.86 / mo** |
| 5 brands + comment sentiment samples | Search ×3 + WeChat Index + comments | **$2.215 / wk** | **$8.86 / mo** |
| 10 brands + WeChat article read/like stats | Search ×3 + WeChat Index + `articles.stats` | **$4.43 / wk** | **$17.72 / mo** |

## Questions

### How much does it cost to run this guide?

At base rates, one sample run costs about **$0.323**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

### What does `wechat.index.history` return?

It returns the recent daily WeChat Index trend series for a keyword (`$0.22/call`). Pair with `wechat.keywords.related` (`$0.22/call`) for related trending terms.

### How do I run sentiment classification on the fetched comments?

FeedMCP returns compact, normalized `Comment` objects ready for your own LLM sentiment classifier or direct summarization inside Claude/ChatGPT via MCP.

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
- [Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)](https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides

---

> Live page: [https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
