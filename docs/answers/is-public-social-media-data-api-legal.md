---
title: "Is using a public social media data API compliant and what are the boundaries? | FeedMCP"
description: "FeedMCP only returns publicly accessible data that does not sit behind a login wall, designed for market research, competitor tracking, sentiment analysis,"
canonical: "https://feedmcp.com/answers/is-public-social-media-data-api-legal/"
---
[Answers](../answers.md)


# Is using a public social media data API compliant and what are the boundaries?

FeedMCP **only returns publicly accessible data** that does not sit behind a login wall, designed for market research, competitor tracking, sentiment analysis, content planning and academic research. It never provides private messages, login-gated content, personal contact details, video downloads or fake engagement.

Callers remain responsible for how retrieved data is used downstream under applicable local laws, copyright rules and data protection regulations. Review our [Acceptable Use Policy](https://feedmcp.com/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers), [Privacy Policy](https://feedmcp.com/privacy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) and [Terms](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers). FeedMCP does not retain fetched content beyond a 24-hour idempotency replay window.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [TikTok video](https://feedmcp.com/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.videos.get` | $0.002 | One video: caption, hashtags, cover, duration, author, and its views, likes, comments, shares and saves |
| [Xiaohongshu note](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.get` | $0.02 | One note: title, text, tags, cover, author, and its likes, saves, comments and shares |
| [YouTube video](https://feedmcp.com/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `youtube.videos.get` | $0.002 | One video: title, description, keywords, duration, channel, views, likes, comments and publish time |
| [Reddit post](https://feedmcp.com/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `reddit.posts.get` | $0.004 | One post: title, body, author, subreddit, score, upvote ratio and comment count |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Analyze public Xiaohongshu posts about camping tents for market research

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/tiktok/videos/get" \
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

### Is using a public social media data API compliant and what are the boundaries?

FeedMCP **only returns publicly accessible data** that does not sit behind a login wall, designed for market research, competitor tracking, sentiment analysis, content planning and academic research. It never provides private messages, login-gated content, personal contact details, video downloads or fake engagement.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.002 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [Is FeedMCP the same as open-source RSS feed-mcp tools?](https://feedmcp.com/answers/feedmcp-is-not-rss-feed-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How much does a social media data API cost? Is there a pay-per-call option?](https://feedmcp.com/answers/how-much-does-social-media-api-cost/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to use TikHub-style Douyin, Xiaohongshu and TikTok endpoints in Claude or Cursor via a hosted MCP server?](https://feedmcp.com/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/is-public-social-media-data-api-legal/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
