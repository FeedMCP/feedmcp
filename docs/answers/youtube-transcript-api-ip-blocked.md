---
title: "youtube-transcript-api is blocked on my cloud server IP—how do I fix it? | FeedMCP"
description: "YouTube aggressively blocks caption requests from AWS, GCP, Vercel and other datacenter IPs. Calling FeedMCP's youtube.videos.transcript.get ($0.006/call,…"
canonical: "https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/"
---
[Answers](../answers.md)


# youtube-transcript-api is blocked on my cloud server IP—how do I fix it?

YouTube aggressively blocks caption requests from AWS, GCP, Vercel and other datacenter IPs. Calling **FeedMCP's `youtube.videos.transcript.get`** (**$0.006/call**, free if no transcript exists) solves IP blocking immediately—and uses the exact same `transcript` format across **TikTok, Instagram, X, LinkedIn, Reddit and Meta ads**.

Returns both full `text` and timed `segments`, ready for LLM summarization or RAG indexing. See our [video transcript guide](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [YouTube transcript](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `youtube.videos.transcript.get` | $0.006 | The full transcript of a YouTube video with timed segments, in a language of your choice; uses YouTube captions, any length |
| [TikTok transcript](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.videos.transcript.get` | $0.006 | What is said in a TikTok video: full text and timed segments; TikTok captions first, AI transcription for videos up to two minutes otherwise |
| [Instagram transcript](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `instagram.posts.transcript.get` | $0.006 | What is said in an Instagram reel or video post: full text and timed segments; AI transcription, videos up to two minutes |
| [X video transcript](https://feedmcp.com/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.posts.transcript.get` | $0.006 | What is said in the video of an X post, as one text; AI transcription, videos up to two minutes |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Extract the transcript of this YouTube video and list 5 key takeaways with timestamps

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/youtube/videos/transcript/get" \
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

### youtube-transcript-api is blocked on my cloud server IP—how do I fix it?

YouTube aggressively blocks caption requests from AWS, GCP, Vercel and other datacenter IPs. Calling **FeedMCP's `youtube.videos.transcript.get`** (**$0.006/call**, free if no transcript exists) solves IP blocking immediately—and uses the exact same `transcript` format across **TikTok, Instagram, X, LinkedIn, Reddit and Meta ads**.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.006 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API?](https://feedmcp.com/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I track competitor ads across Meta, Google, TikTok and LinkedIn with one API?](https://feedmcp.com/answers/track-competitor-ads-meta-google-tiktok-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
