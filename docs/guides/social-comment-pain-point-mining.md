---
title: "Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP | FeedMCP"
description: "Practical MCP workflow and prompt template to extract Voice-of-Customer pain points across global and Chinese social comments."
canonical: "https://feedmcp.com/guides/social-comment-pain-point-mining/"
---
[Guides](../guides.md)


# Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP

The sharpest product insights live in comment sections under competitor posts and review videos. With FeedMCP over MCP, Claude or Cursor can run a multi-platform Voice-of-Customer study in minutes.

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [TikTok video comments](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/tiktok/videos/comments/list` | $0.003 |
| [Reddit post comments](https://feedmcp.com/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/reddit/posts/comments/list` | $0.006 |
| [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/xiaohongshu/notes/comments/list` | $0.03 ($0.07 / $0.10 on automatic fallback) |
| [Douyin video comments](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/videos/comments/list` | $0.003 |
| [YouTube video comments](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/youtube/videos/comments/list` | $0.003 |

## Steps

### 1. Install FeedMCP in Claude Code or Cursor

Follow the [Claude Code](https://feedmcp.com/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) or [Cursor](https://feedmcp.com/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) setup guide with a capped key.

### 2. Require a cost estimate first

Instruct the agent to quote total spend via `find`/`describe` and stay under a hard cap (e.g., $0.10).

### 3. Cluster verbatim quotes

Group comments into Objections, Competitor Flaws, Unmet Needs and Buying Questions with source links.

## Complete code

```text
Use FeedMCP to research customer pain points for "portable espresso maker":
1. First check prices with find/describe and keep total spend under $0.08.
2. Search TikTok (1 call) and Reddit (1 call) for recent discussions, then pull 1-2 pages of comments from the top 3 posts on each platform.
3. Group findings into a table: Theme | Frequency | Representative Quote | Platform | Product/Copy Opportunity.
4. Cite "Data source: FeedMCP" and report actual total spend from meta.billing.
```

> **Prefer an SDK, MCP or Agent Skill?** Install the zero-dependency Python SDK (`pip install feedmcp-sdk` on [PyPI](https://pypi.org/project/feedmcp-sdk/)) or TypeScript SDK (`npm install feedmcp`), connect the [4-tool OAuth MCP server](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) ([GitHub setup](https://github.com/FeedMCP/social-media-mcp)), install our [Agent Skills on skills.sh](https://skills.sh/feedmcp/skills), or inspect the [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json).

## Cost estimate

Use the rates above with the number of pages requested and results returned.

## Questions

### How much does it cost to run this guide?

Use the rates above with the number of pages requested and results returned.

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

HTML version: https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides

---

> Live page: [https://feedmcp.com/guides/social-comment-pain-point-mining/](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
