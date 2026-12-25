---
title: "Xiaohongshu (RedNote) API in Python (2026): No Cookies | FeedMCP"
description: "Working Python code for the Xiaohongshu (RedNote) API—no cookies, login or 461 blocks. Search notes ($0.04) and export comments ($0.03); $0.10 free trial."
canonical: "https://feedmcp.com/guides/xiaohongshu-api-python/"
---
[Guides](../guides.md)


# Xiaohongshu (RedNote) API in Python (2026): No Cookies

Call the Xiaohongshu (RedNote) API in under 40 lines of Python—no account login, no residential proxies, no `xsec_token` or 461 captcha handling. Search notes ($0.04/call), read post details ($0.03/call) and paginate comments to CSV with `X-Max-Price` guardrails and zero charge on failed calls. Browse all [22 Xiaohongshu & PGY endpoints](https://feedmcp.com/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [Xiaohongshu note search](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/xiaohongshu/notes/search` | $0.04 ($0.05 / $0.07 / $0.09 / $0.10 / $0.12 on automatic fallback) |
| [Xiaohongshu note](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/xiaohongshu/notes/get` | $0.03 ($0.07 / $0.10 on automatic fallback) |
| [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/xiaohongshu/notes/comments/list` | $0.03 ($0.07 / $0.10 on automatic fallback) |
| [Xiaohongshu comment replies](https://feedmcp.com/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/xiaohongshu/notes/comments/replies/list` | $0.03 |

## Steps

### 1. Export your API key

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) for $0.10 free trial credit, create a key, and run `export FEEDMCP_API_KEY="fmk_live_…"`.

### 2. Search notes to get note IDs

Call `GET /v1/xiaohongshu/notes/search` ($0.04/call) to list top matching notes.

### 3. Paginate comments into CSV

Loop over `GET /v1/xiaohongshu/notes/comments/list` ($0.03/page) passing `page.next_cursor` until you hit your page cap.

## Complete code

```python
import csv, os, uuid, requests

API = "https://api.feedmcp.com"
HEADERS = {
    "Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}",
    "X-Max-Price": "0.04",
}

def search_notes(keyword: str):
    r = requests.get(f"{API}/v1/xiaohongshu/notes/search", params={"keyword": keyword, "sort": "likes"}, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r.json()["data"]["items"]

def export_comments(note_id: str, max_pages: int = 3, out_csv: str = "xhs_comments.csv"):
    cursor, rows = None, []
    for _ in range(max_pages):
        params = {"id": note_id, **({"cursor": cursor} if cursor else {})}
        headers = {**HEADERS, "Idempotency-Key": str(uuid.uuid4())}
        body = requests.get(f"{API}/v1/xiaohongshu/notes/comments/list", params=params, headers=headers, timeout=30).json()
        if body.get("code") != "ok":
            break
        rows.extend(body["data"]["items"])
        cursor = (body.get("page") or {}).get("next_cursor")
        if not cursor:
            break
    with open(out_csv, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["id", "author", "likes", "created_at", "text"])
        for c in rows:
            w.writerow([c["id"], (c.get("author") or {}).get("name"), c.get("likes"), c.get("created_at"), c.get("text")])
    print(f"Saved {len(rows)} comments to {out_csv}")

if __name__ == "__main__":
    notes = search_notes("camping tent")
    if notes:
        export_comments(notes[0]["id"], max_pages=3)
```

> **Prefer an SDK, MCP or Agent Skill?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) or TypeScript SDK (`npm install feedmcp`), connect the [4-tool OAuth MCP server](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) ([GitHub setup](https://github.com/FeedMCP/social-media-mcp)), install our [Agent Skills on skills.sh](https://skills.sh/feedmcp/skills), or inspect the [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json).

## Cost estimate

At base rates, one sample run costs about **$0.13**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

## Real-world budget examples (Xiaohongshu / RedNote)

| Workload | Endpoints | Estimated calls | Estimated cost |
| --- | --- | --- | --- |
| 1 keyword search + 3 pages of comments | `notes.search` + `notes.comments.list` | 4 calls | **$0.13** |
| Export ~100 top-level comments on one note | `notes.comments.list` ($0.03/page) | 5–10 pages | **$0.15 – $0.30** |
| Pull recent notes from 10 creator profiles | `users.notes.list` ($0.03/call) | 10 calls | **$0.30** |
| PGY creator metrics + keyword trend check | `pgy.creators.metrics` + `pgy.keywords.metrics` | 2 calls | **$0.12** |

Migrating from Playwright or MediaCrawler? Read [Fixing Xiaohongshu 461 & xsec_token errors](https://feedmcp.com/answers/xiaohongshu-error-461-xsec-token/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) and our [Xiaohongshu API comparison](https://feedmcp.com/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Questions

### How much does it cost to run this guide?

At base rates, one sample run costs about **$0.13**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

### Does Xiaohongshu (RedNote) have an official public API?

No. Xiaohongshu does not offer a public read API for general developers to search notes or export comments. FeedMCP provides 22 pay-per-call read-only endpoints (notes, comments, users and 15 PGY creator analytics endpoints) with no Xiaohongshu account required.

### How do I avoid 461 blocks and xsec_token errors in Python?

FeedMCP handles signing, tokens and anti-bot rotation server-side. Your Python script sends standard HTTPS requests with your API key and query parameters—no cookies or Playwright browsers to maintain—and any transient failure returns `charged: false`.

### Can I also fetch Xiaohongshu PGY creator metrics and trending notes with the same key?

Yes. The same API key unlocks all 15 PGY endpoints ($0.04/call) for creator engagement metrics, audience demographics, trending notes and keyword history. See [all 22 Xiaohongshu endpoints](https://feedmcp.com/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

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

HTML version: https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides
