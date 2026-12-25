---
title: "Does Bilibili Have an API? Python Guide for Video Search, Coins, Favorites & Comments (2026) | FeedMCP"
description: "Python guide to the Bilibili API without WBI signing or -412 blocks: search videos ($0.003), fetch views/coins/favorites/danmaku and export paginated comments to CSV ($0.003/call). $0.10 free trial."
canonical: "https://feedmcp.com/guides/bilibili-api-python/"
---
[Guides](../guides.md)


# Does Bilibili Have an API? Python Guide for Video Search, Coins, Favorites & Comments (2026)

Bilibili's official Open Platform mainly serves authorized creators' own uploads rather than public keyword search and comment collection, while direct scraping triggers WBI signature churn and `-412`/`-352` blocks. This Python script chains **keyword search to BV IDs ($0.003) → video details with views, coins, favorites, likes & danmaku ($0.003) → paginated comment CSV export ($0.003/page)** with $0.10 free trial credit and $0.00 on failure. See all [8 Bilibili endpoints](https://feedmcp.com/apis/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) and [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [Bilibili video search](https://feedmcp.com/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/bilibili/videos/search` | $0.003 |
| [Bilibili video](https://feedmcp.com/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/bilibili/videos/get` | $0.003 |
| [Bilibili video comments](https://feedmcp.com/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/bilibili/videos/comments/list` | $0.003 |
| [Bilibili comment replies](https://feedmcp.com/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/bilibili/videos/comments/replies/list` | $0.003 |
| [Bilibili trending searches](https://feedmcp.com/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/bilibili/trends/list` | $0.003 |

## Steps

### 1. Export your API key ($0.10 free trial)

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides), create an API key, and run `export FEEDMCP_API_KEY="fmk_live_…"`.

### 2. Search Bilibili videos to get BV IDs

Call `GET /v1/bilibili/videos/search` ($0.003/call) with `keyword` and `sort` (`general`/`plays`/`latest`) to collect matching BV IDs.

### 3. Read views, coins & favorites and export comments

Call `bilibili.videos.get` ($0.003) — `metrics` directly exposes `views`, `coins`, `favorites`, `likes` and `danmaku` — then paginate `bilibili.videos.comments.list` ($0.003/page) into CSV.

## Complete code

```python
import csv, os, uuid, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def search_bili(keyword: str, sort: str = "plays"):
    r = requests.get(
        f"{API}/v1/bilibili/videos/search",
        params={"keyword": keyword, "sort": sort},
        headers={**AUTH, "X-Max-Price": "0.003"},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]["items"]

def get_video_stats(bvid: str):
    r = requests.get(
        f"{API}/v1/bilibili/videos/get",
        params={"id": bvid},
        headers={**AUTH, "X-Max-Price": "0.003"},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]["item"]

def export_comments(bvid: str, max_pages: int = 3, out_csv: str = "bilibili_comments.csv"):
    cursor, rows = None, []
    for _ in range(max_pages):
        params = {"id": bvid, **({"cursor": cursor} if cursor else {})}
        headers = {**AUTH, "X-Max-Price": "0.003", "Idempotency-Key": str(uuid.uuid4())}
        body = requests.get(f"{API}/v1/bilibili/videos/comments/list", params=params, headers=headers, timeout=30).json()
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
    videos = search_bili("降噪耳机评测", sort="plays")
    if videos:
        bvid = videos[0]["id"]
        v = get_video_stats(bvid)
        m = v["metrics"]
        print(f"{bvid} | {v['title']} | 播放={m['views']} 投币={m['coins']} 收藏={m['favorites']} 点赞={m['likes']}")
        export_comments(bvid, max_pages=3)
```

> **Prefer an SDK, MCP or Agent Skill?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) or TypeScript SDK (`npm install feedmcp`), connect the [4-tool OAuth MCP server](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) ([GitHub setup](https://github.com/FeedMCP/social-media-mcp)), install our [Agent Skills on skills.sh](https://skills.sh/feedmcp/skills), or inspect the [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json).

## Cost estimate

At base rates, one sample run costs about **$0.015**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

## Bilibili cost examples

| Workload | Endpoints | Estimated calls | Estimated cost |
| --- | --- | --- | --- |
| 1 keyword search + video stats + 3 comment pages | `videos.search` + `get` + `comments.list` | 5 calls | **$0.015** (9 runs on free trial) |
| Batch fetch views, coins, favorites & danmaku for 50 BV videos | `bilibili.videos.get` ($0.003/video) | 50 calls | **$0.15** |
| Export 10 pages of comments from one video | `bilibili.videos.comments.list` ($0.003/page) | 10 pages | **$0.03** |
| Daily Bilibili hot search for 30 days | `bilibili.trends.list` ($0.003/call) | 30 calls | **$0.09 / month** |

Hitting `-412` or `-352` blocks? See [Fixing Bilibili 412 & 352 errors](https://feedmcp.com/answers/bilibili-error-412-and-352/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Questions

### How much does it cost to run this guide?

At base rates, one sample run costs about **$0.015**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

### Do I need `view=full` to get coin and favorite counts?

No. `data.item.metrics` directly includes `views`, `coins`, `favorites`, `likes`, `comments`, `shares` and `danmaku` on standard responses.

### Does FeedMCP support nested comment replies on Bilibili?

Yes. Call `GET /v1/bilibili/videos/comments/replies/list` ($0.003/page) with comment `id` and video `post_id` (BV ID).

### Do I need a Bilibili Cookie or SESSDATA?

No. All endpoints read public data without logins or WBI signing, with $0.00 charged on failed calls.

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
- [Does Weibo Have an API? Python Guide for Real-Time Search, Comments & Hot Search (2026)](https://feedmcp.com/guides/weibo-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Does Zhihu Have an API? Python Guide to Search Q&As, Read Full Answers & Comments (2026)](https://feedmcp.com/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays](https://feedmcp.com/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)](https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides
