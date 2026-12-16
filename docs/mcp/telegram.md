---
title: "Telegram MCP Server: 3 Endpoints for AI Agents | FeedMCP"
description: "Telegram remote MCP server for Claude Code, Cursor & Codex: 3 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/telegram/"
---
[MCP](../mcp.md) / [Telegram](../apis/telegram.md)


# Telegram MCP Server: Let Claude, Cursor & AI Agents Read Telegram Data

Connect the **Telegram MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **3 Telegram public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no Telegram login or cookies needed.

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

## 2. All 3 Telegram endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Telegram channel](https://feedmcp.com/apis/telegram/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `telegram.channels.get` | A public channel: title, description, photo, verification, subscribers and media counts | $0.003 |
| [Telegram channel messages](https://feedmcp.com/apis/telegram/channels/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `telegram.channels.posts.list` | A public channel's messages, newest first, with views and reactions, page by page | $0.003 |
| [Telegram message](https://feedmcp.com/apis/telegram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `telegram.posts.get` | One message in a public channel: text, media, views and reactions | $0.003 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Telegram endpoints and their prices" (free)
- "Call `telegram.channels.get` and summarize the results in a Markdown table, capping max_price at $0.003"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Telegram MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Does the Telegram MCP server require my own Telegram login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Telegram MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Telegram HTTP API docs](https://feedmcp.com/apis/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
