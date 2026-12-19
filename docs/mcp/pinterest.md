---
title: "Pinterest MCP Server: 3 Endpoints for AI Agents | FeedMCP"
description: "Pinterest remote MCP server for Claude Code, Cursor & Codex: 3 endpoints from $0.006/call, set up with one command."
canonical: "https://feedmcp.com/mcp/pinterest/"
---
[MCP](../mcp.md) / [Pinterest](../apis/pinterest.md)


# Pinterest MCP Server: Let Claude, Cursor & AI Agents Read Pinterest Data

Connect the **Pinterest MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **3 Pinterest public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.006/call**, failed calls free, no Pinterest login or cookies needed.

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

## 2. All 3 Pinterest endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Pinterest search](https://feedmcp.com/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `pinterest.pins.search` | Search pins by keyword: title, description, image and pinner, page by page | $0.006 |
| [Pinterest pin](https://feedmcp.com/apis/pinterest/pins/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `pinterest.pins.get` | One pin: title, description, image, outbound link, pinner, saves, repins, comments and shares | $0.006 |
| [Pinterest board pins](https://feedmcp.com/apis/pinterest/boards/pins/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `pinterest.boards.pins.list` | A board's pins: title, description, image, pinner and saves, page by page | $0.006 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Pinterest endpoints and their prices" (free)
- "Call `pinterest.pins.search` and summarize the results in a Markdown table, capping max_price at $0.006"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Pinterest MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.006/call with failed calls free.

### Does the Pinterest MCP server require my own Pinterest login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Pinterest MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Pinterest HTTP API docs](https://feedmcp.com/apis/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
