---
title: "YouTube MCP Server (Hosted OAuth 2.1, No Login): 8 Public Data Endpoints for Claude, ChatGPT & Cursor | FeedMCP"
description: "Hosted Streamable HTTP YouTube MCP server (https://api.feedmcp.com/mcp) for Claude, ChatGPT, Claude Code, Cursor & Codex: 8 public endpoints from $0.002/call via 4 compact tools. OAuth 2.1 or API key, no YouTube login or cookies, failed calls free."
canonical: "https://feedmcp.com/mcp/youtube/"
---
[MCP](../mcp.md) / [YouTube](../apis/youtube.md)


# YouTube MCP Server: Let Claude, Cursor & AI Agents Read YouTube Data

Connect the **YouTube MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **8 YouTube public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.002/call**, failed calls free, no YouTube login or cookies needed.

| Verification item | FeedMCP guarantee |
| --- | --- |
| Account & login requirement | Cloud-hosted requests read publicly visible data only—**no YouTube login**, personal account cookies or browser automation required. See [Public-Data Compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp). |
| Commercial use & uptime | Permitted for commercial SaaS, analytics pipelines and AI agents under our [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) and [Public-Data Compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp); live endpoint availability on the [Status page](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp). |
| Billing & spend guardrails | Pure pay-per-call (no monthly subscription); failed, timed-out or not-found calls cost `$0.00`; per-call `X-Max-Price`, per-key spend caps and 24h `Idempotency-Key`. |
| Protocols & SDKs | REST API, [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json), hosted Streamable HTTP MCP (`https://api.feedmcp.com/mcp`, 4 compact tools, OAuth 2.1 or API key), plus Python (`feedmcp-sdk`) and TypeScript (`feedmcp`) SDKs. |

## 1. Add the MCP server to your AI

### Claude Code

```bash
claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp \
  --header "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Cursor (`~/.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "feedmcp": {
      "url": "https://api.feedmcp.com/mcp",
      "headers": {
        "Authorization": "Bearer fmk_live_YOUR_KEY"
      }
    }
  }
}
```

Need an API key? Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) for **$0.10 free trial credit** (no card) and create a spend-capped key for your agent. For WorkBuddy, DeepSeek, ChatGPT, Windsurf, Dify, n8n and OpenClaw, see all [12 AI client guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

## 2. All 8 YouTube endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [YouTube video search](https://feedmcp.com/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.videos.search` | Search videos by keyword, within an upload window, language and country | $0.002 |
| [YouTube video](https://feedmcp.com/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.videos.get` | One video: title, description, keywords, duration, channel, views, likes, comments and publish time | $0.002 |
| [YouTube video comments](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.videos.comments.list` | Comments under a video: text, time, commenter, likes and replies, top or newest first | $0.002 |
| [YouTube channel](https://feedmcp.com/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.channels.get` | A channel: name, description, avatar, country, verification, subscribers, videos and total views | $0.002 |
| [YouTube channel videos](https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.channels.videos.list` | A channel's videos, newest first, with view counts, page by page | $0.002 |
| [YouTube comment replies](https://feedmcp.com/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.videos.comments.replies.list` | Replies under one YouTube comment: text, time, author and likes, page by page | $0.002 |
| [YouTube channel search](https://feedmcp.com/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.channels.search` | Find YouTube channels by keyword: UC… channel ID, name, @handle, description, avatar and subscribers, 20 a page | $0.002 |
| [YouTube transcript](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.videos.transcript.get` | The full transcript of a YouTube video with timed segments, in a language of your choice; uses YouTube captions, any length | $0.006 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all YouTube endpoints and their prices" (free)
- "Call `youtube.videos.search` and summarize the results in a Markdown table, capping max_price at $0.002"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the YouTube MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.002/call with failed calls free.

### Does the YouTube MCP server require my own YouTube login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the YouTube MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [YouTube HTTP API docs](https://feedmcp.com/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
