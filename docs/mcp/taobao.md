---
title: "Taobao MCP Server: 2 Endpoints for AI Agents | FeedMCP"
description: "Taobao remote MCP server for Claude Code, Cursor & Codex: 2 endpoints from $0.007/call, set up with one command."
canonical: "https://feedmcp.com/mcp/taobao/"
---
[MCP](../mcp.md) / [Taobao](../apis/taobao.md)


# Taobao MCP Server: Let Claude, Cursor & AI Agents Read Taobao Data

Connect the **Taobao MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **2 Taobao public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.007/call**, failed calls free, no Taobao login or cookies needed.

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

## 2. All 2 Taobao endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Taobao product search](https://feedmcp.com/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `taobao.products.search` | Search Taobao and Tmall products by keyword: title, price after coupon, list price, shop, location, Tmall or not, free shipping and image, about 20 a page, up to 50 pages. Most prices are affiliate prices after coupon, often below the product page; for the page price, look the id up with the Taobao product endpoint | $0.0209 |
| [Taobao product](https://feedmcp.com/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `taobao.products.get` | One Taobao or Tmall product: title, page price, price and stock of each variant, images, description pictures and shop name, plus list price, price after coupon, units sold, brand, attributes and location when the page shows them | $0.007 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Taobao endpoints and their prices" (free)
- "Call `taobao.products.search` and summarize the results in a Markdown table, capping max_price at $0.0209"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Taobao MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.007/call with failed calls free.

### Does the Taobao MCP server require my own Taobao login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Taobao MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Taobao HTTP API docs](https://feedmcp.com/apis/taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
