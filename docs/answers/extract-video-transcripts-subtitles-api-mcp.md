---
title: "How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP? | FeedMCP"
description: "FeedMCP provides 7 normalized video transcript endpoints (tiktok.videos.transcript.get, youtube.videos.transcript.get, instagram.posts.transcript.get,…"
canonical: "https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/"
---
[Answers](../answers.md)


# How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?

FeedMCP provides **7 normalized video transcript endpoints** (`tiktok.videos.transcript.get`, `youtube.videos.transcript.get`, `instagram.posts.transcript.get`, `x.posts.transcript.get`, `reddit.posts.transcript.get`, `linkedin.posts.transcript.get`, `meta.ads.transcript.get`) returning full plain text (`text`) and timestamped `segments` at **$0.006 per call**—with zero charge if no transcript is available.

Instead of downloading heavy video files and running Whisper locally, calling the transcript endpoint takes seconds at $0.006/video—ideal for having Claude or Cursor tear down hooks and scripts across 10 viral videos at once. See the runnable script in our [Video Transcript Guide](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [TikTok transcript](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.videos.transcript.get` | $0.006 | What is said in a TikTok video: full text and timed segments; TikTok captions first, AI transcription for videos up to two minutes otherwise |
| [YouTube transcript](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `youtube.videos.transcript.get` | $0.006 | The full transcript of a YouTube video with timed segments, in a language of your choice; uses YouTube captions, any length |
| [Instagram transcript](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `instagram.posts.transcript.get` | $0.006 | What is said in an Instagram reel or video post: full text and timed segments; AI transcription, videos up to two minutes |
| [X video transcript](https://feedmcp.com/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.posts.transcript.get` | $0.006 | What is said in the video of an X post, as one text; AI transcription, videos up to two minutes |
| [Meta ad transcript](https://feedmcp.com/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `meta.ads.transcript.get` | $0.006 | What is said in a Meta Ad Library video ad, as one text; captions first, AI transcription for videos up to two minutes otherwise |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Extract the transcripts of these 3 TikTok and YouTube videos via FeedMCP and compare their opening 5-second hooks

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/youtube/videos/transcript/get?id=dQw4w9WgXcQ" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.006"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.006 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?

FeedMCP provides **7 normalized video transcript endpoints** (`tiktok.videos.transcript.get`, `youtube.videos.transcript.get`, `instagram.posts.transcript.get`, `x.posts.transcript.get`, `reddit.posts.transcript.get`, `linkedin.posts.transcript.get`, `meta.ads.transcript.get`) returning full plain text (`text`) and timestamped `segments` at **$0.006 per call**—with zero charge if no transcript is available.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.006 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API?](https://feedmcp.com/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I track competitor ads across Meta, Google, TikTok and LinkedIn with one API?](https://feedmcp.com/answers/track-competitor-ads-meta-google-tiktok-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
