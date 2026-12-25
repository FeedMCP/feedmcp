---
title: "Does Weibo Have an API? Python Guide for Real-Time Search, Comments & Hot Search (2026) | FeedMCP"
description: "Python guide to the Weibo API without cookies or OAuth app approval: real-time keyword search ($0.003), paginated comments & replies ($0.003), and Weibo Hot Search ($0.003). $0.10 free trial."
canonical: "https://feedmcp.com/guides/weibo-api-python/"
---
[Guides](../guides.md)


# Does Weibo Have an API? Python Guide for Real-Time Search, Comments & Hot Search (2026)

Weibo's official search and comment endpoints require developer review or commercial data contracts, while cookie scrapers expire constantly. This Python script calls FeedMCP's Weibo API for **real-time keyword search ($0.003/call), paginated comments & replies ($0.003/page), and Weibo Hot Search ($0.003/call)** with $0.10 free trial credit and $0.00 on failures. See all [8 Weibo endpoints](https://feedmcp.com/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) and [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [Weibo realtime search](https://feedmcp.com/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/weibo/posts/search` | $0.003 |
| [Weibo post comments](https://feedmcp.com/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/weibo/posts/comments/list` | $0.003 |
| [Weibo comment replies](https://feedmcp.com/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/weibo/comments/replies/list` | $0.003 |
| [Weibo trending searches](https://feedmcp.com/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/weibo/trends/list` | $0.003 |
| [Weibo post](https://feedmcp.com/apis/weibo/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/weibo/posts/get` | $0.003 |

## Steps

### 1. Export your API key ($0.10 free trial)

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides), create an API key, and run `export FEEDMCP_API_KEY="fmk_live_…"`.

### 2. Pull Weibo Hot Search and run keyword search

Call `GET /v1/weibo/trends/list` ($0.003) for the top 50 hot topics, then `GET /v1/weibo/posts/search` ($0.003) for live posts matching a keyword.

### 3. Export paginated comments to CSV

Filter posts with `metrics.comments > 0` and paginate `GET /v1/weibo/posts/comments/list` ($0.003/page) via `page.next_cursor` into UTF-8 CSV.

## Complete code

```python
import csv, os, uuid, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def get_hot_search(category: str = "realtime"):
    r = requests.get(
        f"{API}/v1/weibo/trends/list",
        params={"category": category},
        headers={**AUTH, "X-Max-Price": "0.003"},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]["items"]

def search_weibo(keyword: str):
    r = requests.get(
        f"{API}/v1/weibo/posts/search",
        params={"keyword": keyword},
        headers={**AUTH, "X-Max-Price": "0.003"},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]["items"]

def export_comments(post_id: str, max_pages: int = 3, out_csv: str = "weibo_comments.csv"):
    cursor, rows = None, []
    for _ in range(max_pages):
        params = {"id": post_id, "limit": 20, **({"cursor": cursor} if cursor else {})}
        headers = {**AUTH, "X-Max-Price": "0.003", "Idempotency-Key": str(uuid.uuid4())}
        body = requests.get(f"{API}/v1/weibo/posts/comments/list", params=params, headers=headers, timeout=30).json()
        if body.get("code") != "ok":
            break
        rows.extend(body["data"]["items"])
        cursor = (body.get("page") or {}).get("next_cursor")
        if not cursor:
            break
    with open(out_csv, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["id", "author", "likes", "reply_count", "created_at", "text"])
        for c in rows:
            w.writerow([c["id"], (c.get("author") or {}).get("name"), c.get("likes"), c.get("reply_count"), c.get("created_at"), c.get("text")])
    print(f"Saved {len(rows)} comments to {out_csv}")

if __name__ == "__main__":
    trends = get_hot_search("realtime")
    print("Top 3 Weibo Hot:", [t["title"] for t in trends[:3]])
    posts = search_weibo("新能源汽车")
    target = next((p for p in posts if (p.get("metrics") or {}).get("comments", 0) > 0), None)
    if target:
        export_comments(target["id"], max_pages=3)
```

> **Prefer an SDK, MCP or Agent Skill?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) or TypeScript SDK (`npm install feedmcp`), connect the [4-tool OAuth MCP server](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) ([GitHub setup](https://github.com/FeedMCP/social-media-mcp)), install our [Agent Skills on skills.sh](https://skills.sh/feedmcp/skills), or inspect the [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json).

## Cost estimate

At base rates, one sample run costs about **$0.015**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

## Weibo monitoring budget examples

| Workload | Endpoints | Estimated calls | Estimated cost |
| --- | --- | --- | --- |
| Hourly Weibo Hot Search snapshots (24/day) | `weibo.trends.list` ($0.003/call) | 24/day | **$0.072 / day** |
| 10 brand keywords searched + comments on 20 active posts | `posts.search` ($0.003) + `comments.list` ($0.003) | 30 calls | **$0.09** |
| Fetch ~200 comments on one viral post | `weibo.posts.comments.list` (20 per page) | 10 pages | **$0.03** |

Browse free daily archives at [Weibo Hot Search](https://feedmcp.com/tools/hot-search/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) or read [Replacing expired Weibo cookies](https://feedmcp.com/answers/weibo-cookie-expired-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Questions

### How much does it cost to run this guide?

At base rates, one sample run costs about **$0.015**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

### Do I need Weibo Open Platform approval or personal cookies?

No. FeedMCP reads public Weibo posts, comments and hot search without any Weibo login or cookies.

### Can I configure page size and pull nested comment replies?

Yes. `weibo.posts.comments.list` returns 20 comments per page with `page.next_cursor` for the next one, and `weibo.comments.replies.list` ($0.003/page) fetches nested replies.

### Can I combine Weibo with Xiaohongshu, Douyin and WeChat in one script?

Yes. All platforms share one API key and normalized `Post`/`Comment` objects. See [Social Listening API](https://feedmcp.com/social-listening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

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
- [Does Zhihu Have an API? Python Guide to Search Q&As, Read Full Answers & Comments (2026)](https://feedmcp.com/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays](https://feedmcp.com/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)](https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/weibo-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides
