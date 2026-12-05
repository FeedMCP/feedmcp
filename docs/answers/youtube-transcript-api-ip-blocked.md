---
title: "youtube-transcript-api is blocked on my cloud server IP—how do I fix it? | FeedMCP"
description: "YouTube aggressively blocks caption requests from AWS, GCP, Vercel and other datacenter IPs. Calling FeedMCP's youtube.videos.transcript.get ($0.006/call, "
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

- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to use TikHub-style Douyin, Xiaohongshu and TikTok endpoints in Claude or Cursor via a hosted MCP server?](https://feedmcp.com/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can Claude or Cursor read TikTok videos, transcripts, comments, ads and TikTok Shop?](https://feedmcp.com/answers/can-claude-read-tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can AI fetch YouTube video transcripts, comments and channel videos?](https://feedmcp.com/answers/can-ai-read-youtube-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
