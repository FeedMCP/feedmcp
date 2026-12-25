---
title: "Does Douyin Have an API? Python Guide to Search Videos, Views & Comments (2026) | FeedMCP"
description: "Runnable Python guide to the Douyin API without cookies or a_bogus signing: keyword video search ($0.03), video metrics, creator profiles and paginated comment CSV export ($0.003/call). $0.10 free trial."
canonical: "https://feedmcp.com/guides/douyin-api-python/"
---
[Guides](../guides.md)


# Does Douyin Have an API? Python Guide to Search Videos, Views & Comments (2026)

Douyin's official Open Platform restricts keyword video search to brand-owned terms and requires creator authorization for metrics, while DIY scrapers constantly break on `a_bogus` signatures and expired cookies. This under-55-line Python script calls FeedMCP's Douyin API to run **keyword video search ($0.03/call) → video details & views/likes ($0.003/call) → paginated comment CSV export ($0.003/page) → creator profile lookup ($0.003/call)** with $0.10 free sign-up credit and $0.00 charged on failures. See all [29 Douyin & Xingtu endpoints](https://feedmcp.com/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) and [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [Douyin video search](https://feedmcp.com/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/videos/search` | $0.03 |
| [Douyin video](https://feedmcp.com/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/videos/get` | $0.003 |
| [Douyin video comments](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/videos/comments/list` | $0.003 |
| [Douyin account](https://feedmcp.com/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/users/get` | $0.003 |
| [Douyin trending list](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/trends/list` | $0.003 |
| [Xingtu creator rates](https://feedmcp.com/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/xingtu/creators/rates/get` | $0.06 |

## Steps

### 1. Get an API key ($0.10 free credit, no card)

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides), create a spend-capped key, and run `export FEEDMCP_API_KEY="fmk_live_…"`.

### 2. Search Douyin videos by keyword

Call `GET /v1/douyin/videos/search` ($0.03/call) with `keyword`, `sort` (`general`/`likes`/`latest`) and optional `time` filter to retrieve video IDs and engagement metrics.

### 3. Fetch video/author details and export comments to CSV

Query `douyin.videos.get` ($0.003) and `douyin.users.get` ($0.003), then loop `douyin.videos.comments.list` ($0.003/page) using `page.next_cursor` to export comments into UTF-8 CSV.

## Complete code

```python
import csv, os, uuid, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def search_videos(keyword: str, sort: str = "likes", time_range: str = "week"):
    r = requests.get(
        f"{API}/v1/douyin/videos/search",
        params={"keyword": keyword, "sort": sort, "time": time_range},
        headers={**AUTH, "X-Max-Price": "0.03"},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]["items"]

def get_video_and_author(video_id: str, author_id: str | None = None):
    detail = requests.get(
        f"{API}/v1/douyin/videos/get",
        params={"id": video_id},
        headers={**AUTH, "X-Max-Price": "0.003"},
        timeout=30,
    ).json()["data"]["item"]
    author = None
    if author_id:
        author = requests.get(
            f"{API}/v1/douyin/users/get",
            params={"id": author_id},
            headers={**AUTH, "X-Max-Price": "0.003"},
            timeout=30,
        ).json()["data"]["item"]
    return detail, author

def export_comments(video_id: str, max_pages: int = 3, out_csv: str = "douyin_comments.csv"):
    cursor, rows = None, []
    for _ in range(max_pages):
        params = {"id": video_id, "limit": 20, **({"cursor": cursor} if cursor else {})}
        headers = {**AUTH, "X-Max-Price": "0.003", "Idempotency-Key": str(uuid.uuid4())}
        body = requests.get(f"{API}/v1/douyin/videos/comments/list", params=params, headers=headers, timeout=30).json()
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
    videos = search_videos("户外露营帐篷", sort="likes", time_range="week")
    if videos:
        top = videos[0]
        detail, author = get_video_and_author(top["id"], (top.get("author") or {}).get("id"))
        print("Video:", detail["title"] or detail["text"][:40], "metrics:", detail["metrics"])
        if author:
            print("Author:", author["name"], "followers:", author.get("followers"))
        export_comments(top["id"], max_pages=3)
```

> **Prefer an SDK, MCP or Agent Skill?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) or TypeScript SDK (`npm install feedmcp`), connect the [4-tool OAuth MCP server](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) ([GitHub setup](https://github.com/FeedMCP/social-media-mcp)), install our [Agent Skills on skills.sh](https://skills.sh/feedmcp/skills), or inspect the [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json).

## Cost estimate

At base rates, one sample run costs about **$0.045**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

## Douyin workload budget examples

| Workload | Endpoints | Estimated calls | Estimated cost |
| --- | --- | --- | --- |
| 1 keyword search + video/author detail + 3 comment pages | `videos.search` + `get` + `users.get` + `comments.list` | 6 calls | **$0.045** (3 runs on free trial) |
| Export ~100 comments on a known video ID | `douyin.videos.comments.list` ($0.003/page, 20/page) | 5 pages | **$0.015** |
| Monitor latest uploads from 10 competitor accounts | `douyin.users.videos.list` ($0.003/call) | 10 calls | **$0.03** |
| Daily Douyin hot search snapshot for 30 days | `douyin.trends.list` ($0.003/call) | 30 calls | **$0.09 / month** |
| Check Xingtu creator rate card + follower demographics | `xingtu.creators.rates.get` + `followers.get` | 2 calls | **$0.066** |

Migrating from Playwright or MediaCrawler? Read [Douyin a_bogus & msToken replacement](https://feedmcp.com/answers/douyin-a-bogus-mstoken-sec-uid/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) and our [Xingtu + PGY creator screening guide](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Questions

### How much does it cost to run this guide?

At base rates, one sample run costs about **$0.045**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

### Do I still need cookies, proxies or a_bogus signing after replacing my scraper?

No. FeedMCP handles signing and anti-bot rotation server-side. Your script sends standard HTTPS requests with your API key and receives unified `post`, `comment` and `account` objects.

### Can I paginate both top-level comments and nested replies?

Yes. Use `douyin.videos.comments.list` ($0.003/page) for top-level comments and `douyin.videos.comments.replies.list` ($0.003/page with `id` and `post_id`) for nested replies.

### How do I access extra platform-specific fields if needed?

Pass `view=full` on supported endpoints to include reviewed raw platform fields at the same price, or query `douyin.xingtu.videos.report.get` ($0.006) for Xingtu video analytics.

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
- [Does Bilibili Have an API? Python Guide for Video Search, Coins, Favorites & Comments (2026)](https://feedmcp.com/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Weibo Have an API? Python Guide for Real-Time Search, Comments & Hot Search (2026)](https://feedmcp.com/guides/weibo-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Zhihu Have an API? Python Guide to Search Q&As, Read Full Answers & Comments (2026)](https://feedmcp.com/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays](https://feedmcp.com/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)](https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides
