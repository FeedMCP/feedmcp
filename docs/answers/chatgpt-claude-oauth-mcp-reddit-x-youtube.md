---
title: "How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key? | FeedMCP"
description: "Connect Claude Desktop, Claude.ai or ChatGPT to live Reddit, X, YouTube, TikTok, Instagram & LinkedIn data via FeedMCP OAuth 2.1 remote MCP (no API key or cookies)."
canonical: "https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/"
---
[Answers](../answers.md)


# How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?

Add FeedMCP's hosted Streamable HTTP endpoint **`https://api.feedmcp.com/mcp`** as a custom connector in **Claude (web or Desktop) or ChatGPT** and sign in with **OAuth 2.1**—no API key to paste, no local Docker/Playwright scrapers, and no social media cookies. Your assistant gets **4 compact tools** (`find`, `describe`, `call`, `account`) covering live **Reddit** search/subreddits/comments, **X (Twitter)** threads/trends/Articles, **YouTube** transcripts/replies, **LinkedIn** company posts & Ad Library ads, **TikTok** and **Instagram**—with **$0.10 free trial credit** (no card) and `$0.00` charged on failed calls.

In **Claude.ai / Claude Desktop**, go to **Settings → Connectors → Add custom connector** and enter `https://api.feedmcp.com/mcp`. In **ChatGPT**, open **Settings → Apps & Connectors → Create** (developer mode), enter `https://api.feedmcp.com/mcp` and select **OAuth**. Because FeedMCP implements RFC 9728 Protected Resource Metadata and dynamic client registration, sign-in opens in your browser with one click—loading only 4 compact tools instead of 100+ schemas. See [Hosted MCP Setup](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) and [Hosted Social Media MCP Comparison](https://feedmcp.com/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Reddit post search](https://feedmcp.com/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `reddit.posts.search` | $0.004 | Search posts across Reddit by keyword, with score, comment count and subreddit, sorted by relevance, time or score |
| [Subreddit posts](https://feedmcp.com/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `reddit.subreddits.posts.list` | $0.004 | A subreddit's posts, hot, new, top or rising, with score and comment count |
| [X thread](https://feedmcp.com/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.posts.thread.list` | $0.0003 per item ($0.0003–0.015 a call) | The whole conversation around a post: what it replies to and the replies below it; X decides the page size (often 20–40, at most 50) |
| [X trends](https://feedmcp.com/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.trends.list` | $0.009 | Up to 10 current X trends for a country (or worldwide), ordered by rank |
| [YouTube transcript](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `youtube.videos.transcript.get` | $0.006 | The full transcript of a YouTube video with timed segments, in a language of your choice; uses YouTube captions, any length |
| [LinkedIn ad search](https://feedmcp.com/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `linkedin.ads.search` | $0.004 | Search the LinkedIn Ad Library by keyword or company: advertiser, copy, headline, images and videos, ad type and payer, 24 a page; filter by country |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Search Reddit (r/SaaS) and X threads for recent complaints about this competitor, pull the transcript of their latest YouTube review, and check their active ads in the LinkedIn Ad Library

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/reddit/posts/search?keyword=mcp+server" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.004"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.0003 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?

Add FeedMCP's hosted Streamable HTTP endpoint **`https://api.feedmcp.com/mcp`** as a custom connector in **Claude (web or Desktop) or ChatGPT** and sign in with **OAuth 2.1**—no API key to paste, no local Docker/Playwright scrapers, and no social media cookies. Your assistant gets **4 compact tools** (`find`, `describe`, `call`, `account`) covering live **Reddit** search/subreddits/comments, **X (Twitter)** threads/trends/Articles, **YouTube** transcripts/replies, **LinkedIn** company posts & Ad Library ads, **TikTok** and **Instagram**—with **$0.10 free trial credit** (no card) and `$0.00` charged on failed calls.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.0003 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

### Can I cap spend when Claude or ChatGPT queries social data via MCP?

Yes. Finding endpoints (`find`) and checking prices (`describe`) are always free. Every `call` accepts `max_price` (refusing execution above your USD ceiling), failed calls cost `$0.00`, and API keys used in Claude Code, Cursor or Python agents support hard per-key spend caps in the console.

## Related answers

- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API?](https://feedmcp.com/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
