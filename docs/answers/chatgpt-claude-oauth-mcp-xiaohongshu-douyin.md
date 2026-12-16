---
title: "No API Key Needed: Connect ChatGPT or Claude to Xiaohongshu & Douyin via OAuth MCP (2026) | FeedMCP"
description: "In ChatGPT or Claude (web or desktop — Claude Free supports adding a custom remote connector), add a custom MCP connector with the single URL…"
canonical: "https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/"
---
[Answers](../answers.md)


# No API Key Needed: Connect ChatGPT or Claude to Xiaohongshu & Douyin via OAuth MCP (2026)

In **ChatGPT** or **Claude (web or desktop — Claude Free supports adding a custom remote connector)**, add a custom MCP connector with the single URL **`https://api.feedmcp.com/mcp`**, choose **OAuth**, sign in to FeedMCP in your browser with an email code, and click **Allow** — **no API key to copy and no Xiaohongshu or Douyin account required**. New emails automatically receive **$0.10** in free trial credit, billed pay-per-call with **$0.00** charged on failures.

FeedMCP implements the full MCP OAuth 2.1 specification (Authorization Code + PKCE S256, dynamic client registration at `POST /oauth/register`, and rotating refresh tokens), verifiable at `https://api.feedmcp.com/.well-known/oauth-protected-resource/mcp` (RFC 9728) and `https://api.feedmcp.com/.well-known/oauth-authorization-server`. One connection unlocks **22 Xiaohongshu endpoints** (note search `$0.04`, details/comments/replies `$0.03`, PGY creator analytics `$0.04`) and **29 Douyin endpoints** (video search `$0.03`, details/comments/replies/trends/profiles `$0.003`, Xingtu & Ocean Engine Index), plus 19 more platforms. Every OAuth authorization is listed in the [console API keys page](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) for one-click revocation, and agents can check prices with free `find`/`describe` calls and pass `max_price` per call. See [ChatGPT setup](https://feedmcp.com/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers), [Claude setup](https://feedmcp.com/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) and [MCP reference](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).

## Endpoints and pricing

| Endpoint | ID | Price | What it returns |
| --- | --- | --- | --- |
| [Xiaohongshu note search](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.search` | $0.04 ($0.05 / $0.07 / $0.09 / $0.10 / $0.12 on automatic fallback) | Search notes by keyword, ordered by relevance, newest or most liked, within a time range |
| [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `xiaohongshu.notes.comments.list` | $0.03 ($0.07 / $0.10 on automatic fallback) | Comments under a note: text, time, commenter, likes and reply count, page by page |
| [Douyin video search](https://feedmcp.com/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.videos.search` | $0.03 | Search videos by keyword, ordered by relevance, most liked or newest, within a time range |
| [Douyin video comments](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.videos.comments.list` | $0.003 | Comments under a video: text, time, commenter, likes and reply count, page by page |
| [Douyin trending list](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) | `douyin.trends.list` | $0.003 | The Douyin trending list right now: rank, heat and label |

Pay per call with failed calls free. Verify live prices for free via `GET https://api.feedmcp.com/v1/catalog/prices` and cap per-call spend with `X-Max-Price`.

## How to do it

### Option 1: Ask your AI via MCP

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) ($0.10 free trial credit, no card) and create an API key with a spend cap.
2. Add `https://api.feedmcp.com/mcp` to Claude, Cursor, Codex or Cherry Studio via the [MCP setup page](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers) or [Integrations](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers).
3. Ask your AI:

> Use FeedMCP to search Xiaohongshu and Douyin for top posts about sensitive-skin sunscreen, then pull comments from the top result on each platform and summarize buyer pain points

### Option 2: Call the HTTP API directly

```bash
curl "https://api.feedmcp.com/v1/douyin/videos/search?keyword=敏感肌防晒" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.03"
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

### No API Key Needed: Connect ChatGPT or Claude to Xiaohongshu & Douyin via OAuth MCP (2026)

In **ChatGPT** or **Claude (web or desktop — Claude Free supports adding a custom remote connector)**, add a custom MCP connector with the single URL **`https://api.feedmcp.com/mcp`**, choose **OAuth**, sign in to FeedMCP in your browser with an email code, and click **Allow** — **no API key to copy and no Xiaohongshu or Douyin account required**. New emails automatically receive **$0.10** in free trial credit, billed pay-per-call with **$0.00** charged on failures.

### How much do these endpoints cost? Are failed calls billed?

Endpoints on this page start at $0.003 per call with no monthly subscription and non-expiring balances. Bad parameters, timeouts, upstream errors and missing objects are free. New accounts receive $0.10 trial credit, no card required.

### Do I need my own platform account or cookies?

No. FeedMCP reads public data only; calls never go through your personal accounts.

### Where do I paste the FeedMCP URL in Claude and ChatGPT?

In Claude web/desktop: Settings → Connectors → Add custom connector, enter `https://api.feedmcp.com/mcp`, and sign in via OAuth. In ChatGPT web: Settings → Apps & Connectors (developer mode enabled) → Create, enter `https://api.feedmcp.com/mcp`, select OAuth, and click Allow.

### Can one OAuth connection read posts, videos, comments and replies on both Xiaohongshu and Douyin?

Yes. One connection covers Xiaohongshu note search ($0.04) and details/comments/replies ($0.03) alongside Douyin video search ($0.03) and details/comments/replies ($0.003) using identical normalized fields.

### How do I verify OAuth metadata and control AI spend?

Verify OAuth 2.1 metadata at `https://api.feedmcp.com/.well-known/oauth-protected-resource/mcp`. Revoke any authorization anytime in the console, pass `max_price` per call (failures are free), or use a capped API key for hard budget limits.

## Related answers

- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [MediaCrawler keeps breaking or requiring login—what is a reliable API alternative?](https://feedmcp.com/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [How do I run cross-platform comment sentiment and pain-point analysis with AI and MCP?](https://feedmcp.com/answers/social-media-sentiment-analysis-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)
- [Do Chanmama, Qiangua or Newrank have public APIs? What can developers & AI use instead?](https://feedmcp.com/answers/chanmama-qiangua-newrank-api-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers)

---

HTML version: https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-answers
