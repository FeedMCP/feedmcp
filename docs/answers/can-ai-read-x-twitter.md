---
title: "How can AI read X (Twitter) posts, full threads, X Articles and trends? | FeedMCP"
description: "FeedMCP offers 21 X (Twitter) endpoints. Keyword search costs $0.005 per page. Posts, replies, followers, communities, lists and full X Articles cost…"
canonical: "https://feedmcp.com/answers/can-ai-read-x-twitter/"
---
[Answers](../answers.md)


# How can AI read X (Twitter) posts, full threads, X Articles and trends?

FeedMCP offers **21 X (Twitter) endpoints**. Keyword search costs **$0.005 per page**. Posts, replies, followers, communities, lists and **full X Articles** cost **$0.002 per call**. Trends cost **$0.009 per call**. Quotes, mentions, threads and user search cost **$0.0003–$0.0004 per returned item**.

Per-item endpoints bill only for items returned (between a published floor and cap), keeping short threads very cheap. Drop any X URL into Claude or Cursor with FeedMCP MCP to read full threads and X Articles. See [X APIs](https://feedmcp.com/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [X post search](https://feedmcp.com/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.posts.search` | $0.005 | Search posts by keyword, top or latest, with views, likes, reposts, replies and bookmarks |
| [X thread](https://feedmcp.com/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.posts.thread.list` | $0.0003 per item ($0.0003–0.015 a call) | The whole conversation around a post: what it replies to and the replies below it; X decides the page size (often 20–40, at most 50) |
| [X article](https://feedmcp.com/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.posts.article.get` | $0.002 | The X Article (long-form post) a post shares: title, full text, cover, author, views, likes, replies and quotes |
| [X trends](https://feedmcp.com/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.trends.list` | $0.009 | Up to 10 current X trends for a country (or worldwide), ordered by rank |
| [X post quotes](https://feedmcp.com/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `x.posts.quotes.list` | $0.0003 per item ($0.0003–0.006 a call) | Posts that quote a post: text, author, time, views, likes, replies and reposts, about 20 a page, newest first |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Pull the full thread and quote tweets for this X post and group the main viewpoints

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/x/trends/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.009"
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

### How can AI read X (Twitter) posts, full threads, X Articles and trends?

FeedMCP offers **21 X (Twitter) endpoints**. Keyword search costs **$0.005 per page**. Posts, replies, followers, communities, lists and **full X Articles** cost **$0.002 per call**. Trends cost **$0.009 per call**. Quotes, mentions, threads and user search cost **$0.0003–$0.0004 per returned item**.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.0003 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I connect Claude and ChatGPT to live Reddit, X (Twitter), YouTube and LinkedIn data via OAuth MCP without an API key?](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I export a full X (Twitter) thread, quotes and replies?](https://feedmcp.com/answers/export-x-twitter-threads-and-replies/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Official X (Twitter) API is $200/month—what is a cheaper pay-per-call alternative?](https://feedmcp.com/answers/twitter-x-api-100-month-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/can-ai-read-x-twitter/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
