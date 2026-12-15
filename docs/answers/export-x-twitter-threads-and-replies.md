---
title: "How do I export a full X (Twitter) thread, quotes and replies? | FeedMCP"
description: "Use x.posts.thread.list ($0.0003/item, $0.0003–$0.015 per call) to retrieve the full thread in one call, plus x.posts.quotes.list ($0.0003/item, max…"
canonical: "https://feedmcp.com/answers/export-x-twitter-threads-and-replies/"
---
[Answers](../answers.md)


# How do I export a full X (Twitter) thread, quotes and replies?

Use `x.posts.thread.list` (**$0.0003/item**, $0.0003–$0.015 per call) to retrieve the full thread in one call, plus `x.posts.quotes.list` (**$0.0003/item**, max $0.006) and `x.posts.replies.list` (**$0.002/page**) for reactions.

A 10-tweet thread costs just **$0.003**, making it practical to archive X research threads directly into your notes or LLM context. See the [X per-item guide](https://feedmcp.com/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [X thread](https://feedmcp.com/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.posts.thread.list` | $0.0003 per item ($0.0003–0.015 a call) | The whole conversation around a post: what it replies to and the replies below it; X decides the page size (often 20–40, at most 50) |
| [X post quotes](https://feedmcp.com/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.posts.quotes.list` | $0.0003 per item ($0.0003–0.006 a call) | Posts that quote a post: text, author, time, views, likes, replies and reposts, about 20 a page, newest first |
| [X post replies](https://feedmcp.com/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.posts.replies.list` | $0.002 | Replies under a post: text, time, author, likes and reply count |
| [X article](https://feedmcp.com/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.posts.article.get` | $0.002 | The X Article (long-form post) a post shares: title, full text, cover, author, views, likes, replies and quotes |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Export the full text of this X thread and format it as structured Markdown notes

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/x/posts/thread/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.015"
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

### How do I export a full X (Twitter) thread, quotes and replies?

Use `x.posts.thread.list` (**$0.0003/item**, $0.0003–$0.015 per call) to retrieve the full thread in one call, plus `x.posts.quotes.list` (**$0.0003/item**, max $0.006) and `x.posts.replies.list` (**$0.002/page**) for reactions.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.0003 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can AI read X (Twitter) posts, full threads, X Articles and trends?](https://feedmcp.com/answers/can-ai-read-x-twitter/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Official X (Twitter) API is $200/month—what is a cheaper pay-per-call alternative?](https://feedmcp.com/answers/twitter-x-api-100-month-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/export-x-twitter-threads-and-replies/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
