---
title: "Is FeedMCP the same as open-source RSS feed-mcp tools? | FeedMCP"
description: "No. FeedMCP (feedmcp.com) is a hosted social media data MCP server and HTTP API covering 45 platforms including TikTok, YouTube, Instagram, X,…"
canonical: "https://feedmcp.com/answers/feedmcp-is-not-rss-feed-mcp/"
---
[Answers](../answers.md)


# Is FeedMCP the same as open-source RSS feed-mcp tools?

No. **FeedMCP (feedmcp.com) is a hosted social media data MCP server and HTTP API** covering 45 platforms including TikTok, YouTube, Instagram, X, Xiaohongshu, Douyin and WeChat. It is completely separate from open-source `feed-mcp` projects on GitHub that parse RSS or Atom feeds.

If you want Claude, Cursor, Codex or your codebase to query live social posts, comments, profiles, trending topics, ad libraries or creator metrics, connect to `https://api.feedmcp.com/mcp` from `https://feedmcp.com`. Billing is pay-per-call from $0.0005 with failed calls free and $0.10 trial credit on sign-up.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [TikTok video comments](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `tiktok.videos.comments.list` | $0.003 | Comments under a video: text, time, commenter, likes and reply count, page by page |
| [Xiaohongshu note](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.get` | $0.03 ($0.07 / $0.10 on automatic fallback) | One note: title, text, tags, cover, author, and its likes, saves, comments and shares |
| [Douyin trending list](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.trends.list` | $0.003 | The Douyin trending list right now: rank, heat and label |
| [WeChat article full text](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `wechat_mp.articles.get` | $0.03 ($0.05 / $0.06 / $0.08 on automatic fallback) | One WeChat article: title, account, author, publish time, cover, digest and body text |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Use FeedMCP to fetch today's Douyin trending list and top TikTok camping videos

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/douyin/trends/list" \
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

### Is FeedMCP the same as open-source RSS feed-mcp tools?

No. **FeedMCP (feedmcp.com) is a hosted social media data MCP server and HTTP API** covering 45 platforms including TikTok, YouTube, Instagram, X, Xiaohongshu, Douyin and WeChat. It is completely separate from open-source `feed-mcp` projects on GitHub that parse RSS or Atom feeds.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.003 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

### Does FeedMCP parse RSS feeds?

No. FeedMCP focuses strictly on structured public data from 45 social media, e-commerce, ad and AI platforms.

## Related answers

- [Is using a public social media data API compliant and what are the boundaries?](https://feedmcp.com/answers/is-public-social-media-data-api-legal/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How much does a social media data API cost? Is there a pay-per-call option?](https://feedmcp.com/answers/how-much-does-social-media-api-cost/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/feedmcp-is-not-rss-feed-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
