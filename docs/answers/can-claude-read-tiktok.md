---
title: "How can Claude or Cursor read TikTok videos, transcripts, comments, ads and TikTok Shop? | FeedMCP"
description: "With the FeedMCP MCP server installed, Claude and Cursor can call 15 TikTok endpoints (failures free): video search, details, comments, profiles and…"
canonical: "https://feedmcp.com/answers/can-claude-read-tiktok/"
---
[Answers](../answers.md)


# How can Claude or Cursor read TikTok videos, transcripts, comments, ads and TikTok Shop?

With the FeedMCP [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) installed, Claude and Cursor can call **15 TikTok endpoints** (failures free): video search, details, comments, profiles and trending at **$0.003/call**, TikTok Ads Library and TikTok Shop products & reviews at **$0.006/call**, and video transcripts at **$0.006/call**.

The free $0.10 sign-up credit covers 50 core TikTok API calls with no card required. Responses share the exact same schema as YouTube, Instagram and Douyin—ideal for cross-border e-commerce and growth teams. See [TikTok APIs](https://feedmcp.com/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [TikTok video search](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.videos.search` | $0.003 | Search videos by keyword, by relevance or most liked, within a time range and region |
| [TikTok transcript](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.videos.transcript.get` | $0.006 | What is said in a TikTok video: full text and timed segments; TikTok captions first, AI transcription for videos up to two minutes otherwise |
| [TikTok video comments](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.videos.comments.list` | $0.003 | Comments under a video: text, time, commenter, likes and reply count, page by page |
| [TikTok ad search](https://feedmcp.com/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.ads.search` | $0.006 | Search TikTok's public Ads Library (ads shown in Europe) by keyword or advertiser: advertiser, copy, video, first and last shown, reach range, 12 a page |
| [TikTok Shop product search](https://feedmcp.com/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.shop.products.search` | $0.006 | Search TikTok Shop products by keyword: title, price, rating, review count, units sold, shop and image, by country, page by page |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Search TikTok for trending camping lantern videos, then fetch the transcript and first two pages of comments for the top video

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/tiktok/videos/comments/list?id=7700200904678559006" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.003"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.003 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### How can Claude or Cursor read TikTok videos, transcripts, comments, ads and TikTok Shop?

With the FeedMCP [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) installed, Claude and Cursor can call **15 TikTok endpoints** (failures free): video search, details, comments, profiles and trending at **$0.003/call**, TikTok Ads Library and TikTok Shop products & reviews at **$0.006/call**, and video transcripts at **$0.006/call**.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.003 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export TikTok video comments to CSV for product research?](https://feedmcp.com/answers/export-tiktok-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/can-claude-read-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
