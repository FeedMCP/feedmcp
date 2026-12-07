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
| [TikTok video comments](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/tiktok/videos/comments/list` | $0.002 |
| [Reddit post comments](https://feedmcp.com/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/reddit/posts/comments/list` | $0.004 |
| [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/xiaohongshu/notes/comments/list` | $0.02 |
| [Douyin video comments](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/douyin/videos/comments/list` | $0.002 |
| [YouTube video comments](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/youtube/videos/comments/list` | $0.002 |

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

## Cost estimate

A full TikTok + Reddit comment study (~8–10 calls) costs roughly **$0.024–$0.03**.

## Questions

### How much does it cost to run this guide?

A full TikTok + Reddit comment study (~8–10 calls) costs roughly **$0.024–$0.03**.

### Can I do this without writing code?

Yes. Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) in Claude, Cursor or Cherry Studio and run the same workflow in plain language.

## More guides

- [Xiaohongshu (RedNote) API in Python (2026): No Cookies](https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Python guide: Douyin trending, video comments and Xingtu creator rates](https://feedmcp.com/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Low-cost X (Twitter) monitoring with per-item pricing ($0.0003/item)](https://feedmcp.com/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Production guardrails for AI agents: spend caps, X-Max-Price & idempotency](https://feedmcp.com/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides

---

> Live page: [https://feedmcp.com/guides/social-comment-pain-point-mining/](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
