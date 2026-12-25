---
title: "Does Zhihu Have an API? Python Guide to Search Q&As, Read Full Answers & Comments (2026) | FeedMCP"
description: "No-login Python guide to the Zhihu API ($0.003/call across all 10 endpoints): search questions & answers, read full answers, paginate comments & replies, and fetch Zhihu Hot List. $0.10 free trial (33 calls)."
canonical: "https://feedmcp.com/guides/zhihu-api-python/"
---
[Guides](../guides.md)


# Does Zhihu Have an API? Python Guide to Search Q&As, Read Full Answers & Comments (2026)

Zhihu's official Open Platform restricts full-text and comment reads to an authenticated user's own creations. With FeedMCP's **10 public Zhihu endpoints (all flat $0.003/call)**, this Python script runs **keyword search → full answer text → paginated comment CSV export** — your free $0.10 trial covers 33 calls, with $0.00 charged on failure. See all [10 Zhihu endpoints](https://feedmcp.com/apis/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) and [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [Zhihu search](https://feedmcp.com/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/zhihu/posts/search` | $0.003 |
| [Zhihu answer](https://feedmcp.com/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/zhihu/answers/get` | $0.003 |
| [Zhihu answer comments](https://feedmcp.com/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/zhihu/answers/comments/list` | $0.003 |
| [Zhihu question answers](https://feedmcp.com/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/zhihu/questions/answers/list` | $0.003 |
| [Zhihu hot list](https://feedmcp.com/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/zhihu/trends/list` | $0.003 |

## Steps

### 1. Export your API key ($0.10 credit = 50 Zhihu calls)

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides), create a key, and run `export FEEDMCP_API_KEY="fmk_live_…"`.

### 2. Search Zhihu questions and answers

Call `GET /v1/zhihu/posts/search` ($0.003) for matching Q&As, or `zhihu.questions.answers.list` ($0.003) to enumerate answers under a specific question.

### 3. Read full answer text and export comments to CSV

Call `GET /v1/zhihu/answers/get` ($0.003 via `id` or `url`) for full answer text, then loop `zhihu.answers.comments.list` ($0.003/page) to export comments.

## Complete code

```python
import csv, os, uuid, requests

API = "https://api.feedmcp.com"
HEADERS = {
    "Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}",
    "X-Max-Price": "0.003",
}

def search_zhihu(keyword: str):
    r = requests.get(f"{API}/v1/zhihu/posts/search", params={"keyword": keyword}, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r.json()["data"]["items"]

def get_answer_full(answer_id: str):
    r = requests.get(f"{API}/v1/zhihu/answers/get", params={"id": answer_id}, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r.json()["data"]["item"]

def export_answer_comments(answer_id: str, max_pages: int = 3, out_csv: str = "zhihu_comments.csv"):
    cursor, rows = None, []
    for _ in range(max_pages):
        params = {"id": answer_id, "limit": 20, **({"cursor": cursor} if cursor else {})}
        headers = {**HEADERS, "Idempotency-Key": str(uuid.uuid4())}
        body = requests.get(f"{API}/v1/zhihu/answers/comments/list", params=params, headers=headers, timeout=30).json()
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
    items = search_zhihu("洗地机测评")
    if items:
        ans = get_answer_full(items[0]["id"])
        print("Title:", ans.get("title"), "len:", len(ans.get("text") or ""), "likes:", (ans.get("metrics") or {}).get("likes"))
        export_answer_comments(ans["id"], max_pages=3)
```

> **Prefer an SDK, MCP or Agent Skill?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) or TypeScript SDK (`npm install feedmcp`), connect the [4-tool OAuth MCP server](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) ([GitHub setup](https://github.com/FeedMCP/social-media-mcp)), install our [Agent Skills on skills.sh](https://skills.sh/feedmcp/skills), or inspect the [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json).

## Cost estimate

At base rates, one sample run costs about **$0.015**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

## Zhihu batch cost examples

| Workload | Endpoints | Estimated calls | Estimated cost |
| --- | --- | --- | --- |
| Keyword search + 10 full answers + 2 comment pages each | `posts.search` + `answers.get` + `answers.comments.list` | 31 calls | **$0.093** (within free trial) |
| Fetch 5 pages of answers under one popular question | `zhihu.questions.answers.list` ($0.003/page) | 5 pages | **$0.015** |
| Daily Zhihu Hot List for 30 days | `zhihu.trends.list` ($0.003/call) | 30 calls | **$0.09 / month** |

Browse free daily archives at [Zhihu Hot List](https://feedmcp.com/tools/hot-search/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Questions

### How much does it cost to run this guide?

At base rates, one sample run costs about **$0.015**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

### Can I pull both top-level comments and nested replies?

Yes. Use `zhihu.answers.comments.list` ($0.003/page) and `zhihu.comments.replies.list` ($0.003/page).

### How do I list all answers under a known Zhihu question URL?

Pass the question `id` or `url` to `GET /v1/zhihu/questions/answers/list` ($0.003/page) with `sort=default` or `sort=latest`.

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
- [WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays](https://feedmcp.com/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)](https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides
