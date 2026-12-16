---
title: "How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP? | FeedMCP"
description: "Connect FeedMCP to Claude or Cursor to pull normalized comment objects across TikTok ($0.003), Douyin ($0.003), YouTube ($0.003), Reddit ($0.006) and…"
canonical: "https://feedmcp.com/answers/social-media-sentiment-analysis-ai/"
---
[Answers](../answers.md)


# How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?

Connect FeedMCP to Claude or Cursor to pull normalized `comment` objects across TikTok ($0.003), Douyin ($0.003), YouTube ($0.003), Reddit ($0.006) and Xiaohongshu ($0.03) in one prompt, then cluster sentiment, complaints and feature requests automatically.

Because every platform uses the exact same comment schema, one prompt or script covers both global and Chinese channels for Voice-of-Customer (VOC) analysis. See our [comment mining guide](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [TikTok video comments](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.videos.comments.list` | $0.003 | Comments under a video: text, time, commenter, likes and reply count, page by page |
| [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.comments.list` | $0.03 ($0.07 / $0.10 on automatic fallback) | Comments under a note: text, time, commenter, likes and reply count, page by page |
| [Douyin video comments](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.videos.comments.list` | $0.003 | Comments under a video: text, time, commenter, likes and reply count, page by page |
| [Reddit post comments](https://feedmcp.com/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `reddit.posts.comments.list` | $0.006 | Top-level comments under a post: text, time, author and score, page by page |
| [YouTube video comments](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `youtube.videos.comments.list` | $0.003 | Comments under a video: text, time, commenter, likes and replies, top or newest first |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Pull comments from these TikTok, Xiaohongshu and Reddit posts and compare complaints between global and Chinese users

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/tiktok/videos/comments/list" \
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

### How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?

Connect FeedMCP to Claude or Cursor to pull normalized `comment` objects across TikTok ($0.003), Douyin ($0.003), YouTube ($0.003), Reddit ($0.006) and Xiaohongshu ($0.03) in one prompt, then cluster sentiment, complaints and feature requests automatically.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.003 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
