---
title: "How do I find low-follower viral notes and winning topics on Xiaohongshu with AI? | FeedMCP"
description: "Combine xiaohongshu.notes.search ($0.04) with xiaohongshu.users.get ($0.03) or xiaohongshu.pgy.notes.trending ($0.04) via FeedMCP so your AI agent…"
canonical: "https://feedmcp.com/answers/find-low-follower-viral-notes-xiaohongshu/"
---
[Answers](../answers.md)


# How do I find low-follower viral notes and winning topics on Xiaohongshu with AI?

Combine `xiaohongshu.notes.search` (**$0.04**) with `xiaohongshu.users.get` (**$0.03**) or `xiaohongshu.pgy.notes.trending` (**$0.04**) via FeedMCP so your AI agent computes engagement-to-follower ratios and dissects viral titles automatically.

Follow up with `xiaohongshu.notes.comments.list` on winning notes to turn reader questions directly into next week's content brief.

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Xiaohongshu note search](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.search` | $0.04 ($0.05 / $0.07 / $0.09 / $0.10 / $0.12 on automatic fallback) | Search notes by keyword, ordered by relevance, newest or most liked, within a time range |
| [PGY trending notes](https://feedmcp.com/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.pgy.notes.trending` | $0.06 | PGY’s content square boards (Xiaohongshu hot, product seeding, e-commerce, PGY collaborations and more), over the last 3–30 days, with reads, likes, saves and comments |
| [Xiaohongshu creator profile](https://feedmcp.com/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.users.get` | $0.03 | A creator: name, RED ID, bio, avatar, followers, following and likes received |
| [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.comments.list` | $0.03 ($0.07 / $0.10 on automatic fallback) | Comments under a note: text, time, commenter, likes and reply count, page by page |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Search Xiaohongshu for smart pet feeder notes, spot 3 high-engagement notes from smaller accounts and analyze their hooks

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/xiaohongshu/notes/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.04"
```

## Key facts at a glance

| Item | Detail |
| --- | --- |
| Starting price | $0.03 and up (pay per call, no subscription) |
| Failed calls | Free (`charged: false`) |
| Spend guardrails | Per-key spend cap + `X-Max-Price` + `Idempotency-Key` |
| Data scope | Public data only; no platform account login required |
| Access | Remote MCP (`Streamable HTTP`) + REST API + OpenAPI |

## Questions

### How do I find low-follower viral notes and winning topics on Xiaohongshu with AI?

Combine `xiaohongshu.notes.search` (**$0.04**) with `xiaohongshu.users.get` (**$0.03**) or `xiaohongshu.pgy.notes.trending` (**$0.04**) via FeedMCP so your AI agent computes engagement-to-follower ratios and dissects viral titles automatically.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.03 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

## Related answers

- [What is Xiaohongshu PGY (Pugongying) data, and is there an API for creator metrics?](https://feedmcp.com/answers/what-is-xiaohongshu-pgy-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Do Chanmama, Qiangua or Newrank have public APIs? What can developers & AI use instead?](https://feedmcp.com/answers/chanmama-qiangua-newrank-api-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/find-low-follower-viral-notes-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
