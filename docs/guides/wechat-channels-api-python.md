---
title: "WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays | FeedMCP"
description: "Python tutorial for the WeChat Channels API (no WeChat login): locate channels ($0.02), track creator videos & comments ($0.02/page), fetch replies ($0.015) and list live replays ($0.05)."
canonical: "https://feedmcp.com/guides/wechat-channels-api-python/"
---
[Guides](../guides.md)


# WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays

WeChat's official Channels documentation only covers a merchant's own store and creator tools, with no public endpoints to track other accounts' videos, comments or live replays. This Python script uses FeedMCP's **7 public WeChat Channels endpoints** to **find accounts ($0.02) → poll new videos ($0.02/page) → export comments & replies ($0.02 / $0.015) → list live replays ($0.05/page)** with $0.00 charged on failure and $0.10 free trial credit. See all [7 WeChat Channels endpoints](https://feedmcp.com/apis/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [WeChat account search](https://feedmcp.com/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/wechat/accounts/search` | $0.02 |
| [WeChat Channels account videos](https://feedmcp.com/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/wechat_channels/users/videos/list` | $0.02 |
| [WeChat Channels video comments](https://feedmcp.com/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/wechat_channels/videos/comments/list` | $0.02 |
| [WeChat Channels comment replies](https://feedmcp.com/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/wechat_channels/videos/comments/replies/list` | $0.015 |
| [WeChat Channels live replays](https://feedmcp.com/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/wechat_channels/users/live_replays/list` | $0.05 |
| [WeChat Channels video search](https://feedmcp.com/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/wechat_channels/videos/search` | $0.02 |

## Steps

### 1. Resolve the target WeChat Channels account ID

Call `GET /v1/wechat/accounts/search` ($0.02, `type=channels`) to look up the account and get its stable `id`.

### 2. Poll recent videos and live replays on a schedule

Call `wechat_channels.users.videos.list` ($0.02/page) for new uploads and `wechat_channels.users.live_replays.list` ($0.05/page) for replay title, start time, duration and engagement metrics.

### 3. Export comments and replies for newly published videos

Paginate `wechat_channels.videos.comments.list` ($0.02/page) into CSV and optionally pull nested replies via `wechat_channels.videos.comments.replies.list` ($0.015/page).

## Complete code

```python
import csv, os, uuid, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def find_channel_id(name: str) -> str:
    r = requests.get(
        f"{API}/v1/wechat/accounts/search",
        params={"keyword": name, "type": "channels"},
        headers={**AUTH, "X-Max-Price": "0.02"},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]["items"][0]["id"]

def fetch_channel_snapshot(channel_id: str):
    videos = requests.get(
        f"{API}/v1/wechat_channels/users/videos/list",
        params={"id": channel_id},
        headers={**AUTH, "X-Max-Price": "0.02"},
        timeout=30,
    ).json()["data"]["items"]
    replays = requests.get(
        f"{API}/v1/wechat_channels/users/live_replays/list",
        params={"id": channel_id},
        headers={**AUTH, "X-Max-Price": "0.05"},
        timeout=30,
    ).json()["data"]["items"]
    return videos, replays

def export_video_comments(video_id: str, max_pages: int = 2, out_csv: str = "channels_comments.csv"):
    cursor, rows = None, []
    for _ in range(max_pages):
        params = {"id": video_id, **({"cursor": cursor} if cursor else {})}
        headers = {**AUTH, "X-Max-Price": "0.02", "Idempotency-Key": str(uuid.uuid4())}
        body = requests.get(f"{API}/v1/wechat_channels/videos/comments/list", params=params, headers=headers, timeout=30).json()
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
    cid = find_channel_id("新能源评测")
    videos, replays = fetch_channel_snapshot(cid)
    print(f"Videos: {len(videos)}, Live replays: {len(replays)}")
    if videos:
        export_video_comments(videos[0]["id"], max_pages=1)
```

> **Prefer an SDK, MCP or Agent Skill?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) or TypeScript SDK (`npm install feedmcp`), connect the [4-tool OAuth MCP server](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) ([GitHub setup](https://github.com/FeedMCP/social-media-mcp)), install our [Agent Skills on skills.sh](https://skills.sh/feedmcp/skills), or inspect the [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json).

## Cost estimate

One snapshot of a known channel (1 page of videos `$0.02` + 1 comment page `$0.02` + 1 live replay page `$0.05`) costs **$0.09**, fully covered by the `$0.10` free trial credit; tracking 5 accounts weekly costs ~$0.35/week.

## Recurring tracking cost estimates

| Schedule & scope | Endpoints | Calls/run | Cost/run |
| --- | --- | --- | --- |
| Daily new video check across 5 channels | `users.videos.list` ($0.02/page) | 5 calls | **$0.10 / day** |
| Weekly live replay tracking across 5 channels | `users.live_replays.list` ($0.05/page) | 5 calls | **$0.25 / week** |
| Keyword video search + 2 pages of comments | `videos.search` + `videos.comments.list` | 3 calls | **$0.06** |

## Questions

### How much does it cost to run this guide?

One snapshot of a known channel (1 page of videos `$0.02` + 1 comment page `$0.02` + 1 live replay page `$0.05`) costs **$0.09**, fully covered by the `$0.10` free trial credit; tracking 5 accounts weekly costs ~$0.35/week.

### What fields does the WeChat Channels live replay endpoint return?

A paginated list of normalized `Post` objects containing title, start timestamp (`created_at`), duration (`duration_seconds`), cover and engagement metrics (likes, comments, shares, favorites).

### Can I also search WeChat Channels videos by keyword?

Yes. `wechat_channels.videos.search` ($0.02/call) supports keyword search with sort (`relevance`/`latest`/`hot`), time range and duration filters.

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
- [Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Daily E-Commerce Trend Tracking: Douyin & Xiaohongshu Keyword Heat API Guide (2026)](https://feedmcp.com/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Douyin Xingtu + Xiaohongshu PGY Creator Screening API Guide: Followers, Rates & Audience (2026)](https://feedmcp.com/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides

---

> Live page: [https://feedmcp.com/guides/wechat-channels-api-python/](https://feedmcp.com/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
