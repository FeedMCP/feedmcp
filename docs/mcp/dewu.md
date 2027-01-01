---
title: "Dewu (POIZON) MCP Server: 3 Endpoints for AI Agents | FeedMCP"
description: "Dewu (POIZON) remote MCP server for Claude Code, Cursor & Codex: 3 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/dewu/"
---
[MCP](../mcp.md) / [Dewu (POIZON)](../apis/dewu.md)


# Dewu (POIZON) MCP Server: Let Claude, Cursor & AI Agents Read Dewu (POIZON) Data

Connect the **Dewu (POIZON) MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **3 Dewu (POIZON) public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no Dewu (POIZON) login or cookies needed.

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

## 2. All 3 Dewu (POIZON) endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Dewu (POIZON) search](https://feedmcp.com/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `dewu.products.search` | Search POIZON, Dewu's international store, by keyword or style code: English title, style code, brand, category, release date, lowest price, units sold and image, 20 a page, page by page. Prices are in Korean won; keywords work in Chinese and English | $0.0159 |
| [Dewu (POIZON) price by size](https://feedmcp.com/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `dewu.products.sizes.get` | Price and availability of every size of one product on POIZON, Dewu's international store, plus the highest price, style code, brand, release date, specs and images. Prices are in Korean won; the spu_id it returns works with the Dewu product price endpoint for the price in CNY | $0.003 |
| [Dewu (POIZON) product price](https://feedmcp.com/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `dewu.products.get` | One Dewu product: lowest and highest price, official retail price, style code, brand, category, every size and images. Prices are in CNY from Dewu in China; the price and stock of each size are not included | $0.025 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Dewu (POIZON) endpoints and their prices" (free)
- "Call `dewu.products.search` and summarize the results in a Markdown table, capping max_price at $0.0159"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Dewu (POIZON) MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Does the Dewu (POIZON) MCP server require my own Dewu (POIZON) login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Dewu (POIZON) MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Dewu (POIZON) HTTP API docs](https://feedmcp.com/apis/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
