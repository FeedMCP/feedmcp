---
title: "Alibaba.com MCP Server: 2 Endpoints for AI Agents | FeedMCP"
description: "Alibaba.com remote MCP server for Claude Code, Cursor & Codex: 2 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/alibaba/"
---
[MCP](../mcp.md) / [Alibaba.com](../apis/alibaba.md)


# Alibaba.com MCP Server: Let Claude, Cursor & AI Agents Read Alibaba.com Data

Connect the **Alibaba.com MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **2 Alibaba.com public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no Alibaba.com login or cookies needed.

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

## 2. All 2 Alibaba.com endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Alibaba.com search](https://feedmcp.com/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `alibaba.products.search` | Search wholesale products on Alibaba.com: title, price range, quantity tiers, minimum order, units sold, certificates, and the supplier with country, years and rating, by sales, price range or supplier country, 48 a page, up to 10 pages | $0.006 |
| [Alibaba.com product](https://feedmcp.com/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `alibaba.products.get` | One Alibaba.com product: title, description, price range, quantity tiers, minimum order, units sold, variants, specs, certificates, images, video and ships-from country, plus the supplier's years, rating, review count and on-time delivery rate | $0.003 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Alibaba.com endpoints and their prices" (free)
- "Call `alibaba.products.search` and summarize the results in a Markdown table, capping max_price at $0.006"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Alibaba.com MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Does the Alibaba.com MCP server require my own Alibaba.com login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Alibaba.com MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Alibaba.com HTTP API docs](https://feedmcp.com/apis/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
