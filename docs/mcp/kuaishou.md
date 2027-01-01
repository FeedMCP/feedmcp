---
title: "Kuaishou MCP Server: 9 Endpoints for AI Agents | FeedMCP"
description: "Kuaishou remote MCP server for Claude Code, Cursor & Codex: 9 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/kuaishou/"
---
[MCP](../mcp.md) / [Kuaishou](../apis/kuaishou.md)


# Kuaishou MCP Server: Let Claude, Cursor & AI Agents Read Kuaishou Data

Connect the **Kuaishou MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **9 Kuaishou public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no Kuaishou login or cookies needed.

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

Need an API key? Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) for **$0.10 free trial credit** (no card) and create a spend-capped key for your agent. For WorkBuddy, DeepSeek, ChatGPT, Windsurf, Dify, n8n and OpenClaw, see all [15 AI client guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

## 2. All 9 Kuaishou endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Kuaishou video search](https://feedmcp.com/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `kuaishou.videos.search` | Search Kuaishou videos by keyword, with plays, likes and comments | $0.03 |
| [Kuaishou video](https://feedmcp.com/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `kuaishou.videos.get` | One video: caption, cover, duration, author, plays, likes, comments, shares and saves | $0.003 |
| [Kuaishou video comments](https://feedmcp.com/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `kuaishou.videos.comments.list` | Comments under a video: text, time, commenter, likes and replies, page by page | $0.003 |
| [Kuaishou profile](https://feedmcp.com/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `kuaishou.users.get` | An account: name, Kuaishou ID, bio, avatar, verification, followers, following, videos and likes | $0.03 |
| [Kuaishou account videos](https://feedmcp.com/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `kuaishou.users.videos.list` | An account's videos, newest first, with plays, page by page | $0.03 |
| [Kuaishou trending](https://feedmcp.com/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `kuaishou.trends.list` | Kuaishou trending terms and their heat right now | $0.003 |
| [Kuaishou Shop best sellers](https://feedmcp.com/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `kuaishou.shop.bestsellers.list` | The products selling best on Kuaishou right now, the whole list in one call (up to 50): rank, title, price, popularity, positive review rate, shop ID and image | $0.003 |
| [Kuaishou comment replies](https://feedmcp.com/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `kuaishou.videos.comments.replies.list` | Replies under one Kuaishou comment: text, time, author and likes, page by page | $0.003 |
| [Kuaishou account search](https://feedmcp.com/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `kuaishou.users.search` | Find Kuaishou accounts by keyword: numeric user ID, name, avatar, bio, verification, followers and videos, 20 a page | $0.03 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Kuaishou endpoints and their prices" (free)
- "Call `kuaishou.videos.search` and summarize the results in a Markdown table, capping max_price at $0.03"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Kuaishou MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Does the Kuaishou MCP server require my own Kuaishou login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Kuaishou MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Kuaishou HTTP API docs](https://feedmcp.com/apis/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
