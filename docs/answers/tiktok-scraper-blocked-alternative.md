---
title: "TikTok scraper blocked or returning empty responses—what pay-per-call API works? | FeedMCP"
description: "Self-hosted TikTok scrapers frequently break on signatures and captchas. FeedMCP gives you 15 ready-to-call TikTok endpoints: videos, comments, profiles an"
canonical: "https://feedmcp.com/answers/tiktok-scraper-blocked-alternative/"
---
[Answers](../answers.md)


# TikTok scraper blocked or returning empty responses—what pay-per-call API works?

Self-hosted TikTok scrapers frequently break on signatures and captchas. **FeedMCP** gives you **15 ready-to-call TikTok endpoints**: videos, comments, profiles and trends at **$0.002/call**, Ads Library and TikTok Shop at **$0.004/call**, and transcripts at **$0.006/call**—and failed or empty non-search calls are **free**.

No residential proxy bills or monthly subscriptions—test up to 50 core calls with the $0.10 free trial credit first. See our [Douyin & TikTok API comparison](https://feedmcp.com/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [TikTok video search](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.videos.search` | $0.002 | Search videos by keyword, by relevance or most liked, within a time range and region |
| [TikTok video](https://feedmcp.com/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.videos.get` | $0.002 | One video: caption, hashtags, cover, duration, author, and its views, likes, comments, shares and saves |
| [TikTok video comments](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.videos.comments.list` | $0.002 | Comments under a video: text, time, commenter, likes and reply count, page by page |
| [TikTok transcript](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.videos.transcript.get` | $0.006 | What is said in a TikTok video: full text and timed segments; TikTok captions first, AI transcription for videos up to two minutes otherwise |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Search TikTok for the top 5 "standing desk" videos and list their views and likes

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/tiktok/videos/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.002"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.002 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### TikTok scraper blocked or returning empty responses—what pay-per-call API works?

Self-hosted TikTok scrapers frequently break on signatures and captchas. **FeedMCP** gives you **15 ready-to-call TikTok endpoints**: videos, comments, profiles and trends at **$0.002/call**, Ads Library and TikTok Shop at **$0.004/call**, and transcripts at **$0.006/call**—and failed or empty non-search calls are **free**.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.002 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to use TikHub-style Douyin, Xiaohongshu and TikTok endpoints in Claude or Cursor via a hosted MCP server?](https://feedmcp.com/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can Claude or Cursor read TikTok videos, transcripts, comments, ads and TikTok Shop?](https://feedmcp.com/answers/can-claude-read-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export TikTok video comments to CSV for product research?](https://feedmcp.com/answers/export-tiktok-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/tiktok-scraper-blocked-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
