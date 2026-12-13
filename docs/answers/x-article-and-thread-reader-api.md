---
title: "Is there an API to read full X (Twitter) Articles programmatically? | FeedMCP"
description: "Yes. Call FeedMCP's x.posts.article.get ($0.002/call) with the post/article ID to fetch the full X Article text, or x.posts.thread.list ($0.0003/item) for "
canonical: "https://feedmcp.com/answers/x-article-and-thread-reader-api/"
---
[Answers](../answers.md)


# Is there an API to read full X (Twitter) Articles programmatically?

Yes. Call FeedMCP's **`x.posts.article.get`** (**$0.002/call**) with the post/article ID to fetch the full X Article text, or **`x.posts.thread.list`** (**$0.0003/item**) for multi-tweet threads.

Standard web fetchers often fail to render X Articles behind X's client-side app; FeedMCP returns clean structured text ready for summarization or translation.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [X article](https://feedmcp.com/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.posts.article.get` | $0.002 | The X Article (long-form post) a post shares: title, full text, cover, author, views, likes, replies and quotes |
| [X thread](https://feedmcp.com/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.posts.thread.list` | $0.0003 per item ($0.0003–0.015 a call) | The whole conversation around a post: what it replies to and the replies below it; X decides the page size (often 20–40, at most 50) |
| [X post](https://feedmcp.com/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.posts.get` | $0.002 | One post: text, media, author, views, likes, reposts, quotes, replies and bookmarks |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Read the full text of this X Article and summarize it into 5 key bullet points

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/x/posts/article/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.002"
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

### Is there an API to read full X (Twitter) Articles programmatically?

Yes. Call FeedMCP's **`x.posts.article.get`** (**$0.002/call**) with the post/article ID to fetch the full X Article text, or **`x.posts.thread.list`** (**$0.0003/item**) for multi-tweet threads.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.0003 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can AI read X (Twitter) posts, full threads, X Articles and trends?](https://feedmcp.com/answers/can-ai-read-x-twitter/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export a full X (Twitter) thread, quotes and replies?](https://feedmcp.com/answers/export-x-twitter-threads-and-replies/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Official X (Twitter) API is $200/month—what is a cheaper pay-per-call alternative?](https://feedmcp.com/answers/twitter-x-api-100-month-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/x-article-and-thread-reader-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
