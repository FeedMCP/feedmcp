---
title: "How do I batch export transcripts and comments for a YouTube channel? | FeedMCP"
description: "List a channel's video IDs with youtube.channels.videos.list ($0.002/page), then call youtube.videos.transcript.get ($0.006) and…"
canonical: "https://feedmcp.com/answers/export-youtube-comments-and-transcripts/"
---
[Answers](../answers.md)


# How do I batch export transcripts and comments for a YouTube channel?

List a channel's video IDs with `youtube.channels.videos.list` (**$0.002/page**), then call `youtube.videos.transcript.get` (**$0.006**) and `youtube.videos.comments.list` (**$0.002/page**) per video. Processing 20 videos (transcripts + first page of comments) costs **$0.162** total.

Missing transcripts return `not_found` at zero cost. See our [multi-platform video transcript guide](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [YouTube channel videos](https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `youtube.channels.videos.list` | $0.002 | A channel's videos, newest first, with view counts, page by page |
| [YouTube transcript](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `youtube.videos.transcript.get` | $0.006 | The full transcript of a YouTube video with timed segments, in a language of your choice; uses YouTube captions, any length |
| [YouTube video comments](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `youtube.videos.comments.list` | $0.002 | Comments under a video: text, time, commenter, likes and replies, top or newest first |
| [YouTube comment replies](https://feedmcp.com/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `youtube.videos.comments.replies.list` | $0.002 | Replies under one YouTube comment: text, time, author and likes, page by page |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> List the last 5 videos from this YouTube channel and summarize the transcripts of the latest two

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/youtube/channels/videos/list" \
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

### How do I batch export transcripts and comments for a YouTube channel?

List a channel's video IDs with `youtube.channels.videos.list` (**$0.002/page**), then call `youtube.videos.transcript.get` (**$0.006**) and `youtube.videos.comments.list` (**$0.002/page**) per video. Processing 20 videos (transcripts + first page of comments) costs **$0.162** total.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.002 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can AI fetch YouTube video transcripts, comments and channel videos?](https://feedmcp.com/answers/can-ai-read-youtube-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export TikTok video comments to CSV for product research?](https://feedmcp.com/answers/export-tiktok-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/export-youtube-comments-and-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
