---
title: "Reddit Data API in Python (2026): Self-Serve Keyword Search, Subreddit Rising Feeds & Comments | FeedMCP"
description: "Self-serve pay-per-call Reddit API in Python ($0.006/call, no commercial approval queue or monthly minimum): sitewide search, subreddit hot/rising feeds, post comments & captions."
canonical: "https://feedmcp.com/guides/reddit-api-python-monitoring-comments/"
---
[Guides](../guides.md)


# Reddit Data API in Python (2026): Self-Serve Keyword Search, Subreddit Rising Feeds & Comments

After Reddit tightened commercial Data API approvals, indie SaaS builders and AI agent teams needed a self-serve, pay-per-call way to monitor public subreddits and discussions without monthly minimums. This Python guide uses FeedMCP (`$0.006/call`, `$0/mo` minimum, `$0.00` on failed calls) to search sitewide mentions, scan subreddit `hot` and `rising` feeds, and pull top-level post comments for pain-point discovery. Browse all [6 Reddit endpoints](https://feedmcp.com/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [Reddit post search](https://feedmcp.com/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/reddit/posts/search` | $0.006 |
| [Subreddit posts](https://feedmcp.com/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/reddit/subreddits/posts/list` | $0.006 |
| [Reddit post](https://feedmcp.com/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/reddit/posts/get` | $0.006 |
| [Reddit post comments](https://feedmcp.com/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/reddit/posts/comments/list` | $0.006 |
| [Reddit video transcript](https://feedmcp.com/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/reddit/posts/transcript/get` | $0.006 |

## Steps

### 1. Export your spend-capped API key

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) for $0.10 free trial credit (25 Reddit API calls, no card) and run `export FEEDMCP_API_KEY="fmk_live_…"`.

### 2. Combine sitewide search with subreddit rising/hot feeds

Use `/v1/reddit/posts/search` (`sort="relevance"`, `time="week"`) for brand/competitor mentions and `/v1/reddit/subreddits/posts/list` (`id="SaaS"`, `sort="rising"`) to spot emerging threads early.

### 3. Pull post comments for product & competitor analysis

Call `/v1/reddit/posts/comments/list` ($0.006/page) on the highest-comment threads, passing `page.next_cursor` only when you need additional pages.

## Complete code

```python
import os, uuid, requests

API = "https://api.feedmcp.com"
HEADERS = {
    "Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}",
    "X-Max-Price": "0.006",
}

def rd_get(path: str, params: dict):
    r = requests.get(
        f"{API}{path}",
        params=params,
        headers={**HEADERS, "Idempotency-Key": str(uuid.uuid4())},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]

# 1. Sitewide Reddit keyword search ($0.006/call)
hits = rd_get("/v1/reddit/posts/search", {"keyword": "CRM pricing too expensive", "sort": "relevance", "time": "month"})["items"]

# 2. Rising posts in r/SaaS ($0.006/call)
rising = rd_get("/v1/reddit/subreddits/posts/list", {"id": "SaaS", "sort": "rising"})["items"]

# 3. Pull comments from the top 2 matching discussions ($0.006/call each)
for post in hits[:2]:
    comments = rd_get("/v1/reddit/posts/comments/list", {"url": post["url"]})["items"]
    print(f"[{post.get('subreddit')}] {post['title'][:65]} -> {len(comments)} comments")
```

> **Prefer an SDK, MCP or Agent Skill?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) or TypeScript SDK (`npm install feedmcp`), connect the [4-tool OAuth MCP server](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) ([GitHub setup](https://github.com/FeedMCP/social-media-mcp)), install our [Agent Skills on skills.sh](https://skills.sh/feedmcp/skills), or inspect the [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json).

## Cost estimate

At base rates, one sample run costs about **$0.024**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

## Questions

### How much does it cost to run this guide?

At base rates, one sample run costs about **$0.024**. Pagination and automatic backup rates can change the total. Check meta.billing for actual charges.

### What comment depth and transcript scope should I expect on Reddit?

`/v1/reddit/posts/comments/list` returns paginated top-level comments with author, score, and timestamp; `/v1/reddit/posts/transcript/get` extracts native Reddit video captions (returning `$0.00` / `charged: false` when a video has no captions).

### Can Claude or ChatGPT query Reddit alongside X and YouTube without code?

Yes—connect `https://api.feedmcp.com/mcp` via OAuth 2.1 (no API key) to search Reddit, X, YouTube, and LinkedIn in one conversation. See the [OAuth MCP guide](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides).

### Can I do this without writing code?

Yes. Connect the [FeedMCP hosted MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) (`https://api.feedmcp.com/mcp`) in ChatGPT, Claude (OAuth 2.1 sign-in, no API key), Cursor or Codex and run the same workflow in plain English.

## More guides

- [YouTube Data API in Python (2026): Bypass the 100-Search Quota Wall, Pull Transcripts & Nested Replies](https://feedmcp.com/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [LinkedIn Public Data & Ad Library API in Python (2026): No Login, No Cookies, Commercial-Safe](https://feedmcp.com/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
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
- [Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides
