---
title: "Walmart MCP Server: 4 Endpoints for AI Agents | FeedMCP"
description: "Walmart remote MCP server for Claude Code, Cursor & Codex: 4 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/walmart/"
---
[MCP](../mcp.md) / [Walmart](../apis/walmart.md)


# Walmart MCP Server: Let Claude, Cursor & AI Agents Read Walmart Data

Connect the **Walmart MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **4 Walmart public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no Walmart login or cookies needed.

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

## 2. All 4 Walmart endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Walmart search](https://feedmcp.com/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `walmart.products.search` | Search Walmart.com products by keyword: title, price, was price, rating, review count, in stock or not, seller, category and image, 20–40 a page | $0.006 |
| [Walmart product](https://feedmcp.com/apis/walmart/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `walmart.products.get` | One Walmart.com product: title, price, was price, brand, rating, review count, in stock or not, description and all images | $0.003 |
| [Walmart category products](https://feedmcp.com/apis/walmart/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `walmart.categories.products.list` | Products in a Walmart.com category: title, price, was price, rating, review count, in stock or not, seller and image, by best sellers, rating, newest or price, about 40 a page, up to 25 pages | $0.003 |
| [Walmart product reviews](https://feedmcp.com/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `walmart.products.reviews.list` | A Walmart product's buyer reviews: title, text, stars, date, helpful votes and verified purchase, up to 40 in one call, with no further pages | $0.006 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Walmart endpoints and their prices" (free)
- "Call `walmart.products.search` and summarize the results in a Markdown table, capping max_price at $0.006"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Walmart MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Does the Walmart MCP server require my own Walmart login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Walmart MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Walmart HTTP API docs](https://feedmcp.com/apis/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
