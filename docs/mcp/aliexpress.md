---
title: "AliExpress MCP Server: 3 Endpoints for AI Agents | FeedMCP"
description: "AliExpress remote MCP server for Claude Code, Cursor & Codex: 3 endpoints from $0.006/call, set up with one command."
canonical: "https://feedmcp.com/mcp/aliexpress/"
---
[MCP](../mcp.md) / [AliExpress](../apis/aliexpress.md)


# AliExpress MCP Server: Let Claude, Cursor & AI Agents Read AliExpress Data

Connect the **AliExpress MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **3 AliExpress public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.006/call**, failed calls free, no AliExpress login or cookies needed.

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

## 2. All 3 AliExpress endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [AliExpress search](https://feedmcp.com/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `aliexpress.products.search` | Search AliExpress products by keyword: title, price, list price, rating, units sold and images, by sales or price, about 20 in one call, with no further pages | $0.006 |
| [AliExpress product](https://feedmcp.com/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `aliexpress.products.get` | One AliExpress product: title, description, price, list price, rating, review count, units sold, price and stock of each variant, shipping fee and origin, specs, images, video and store, for the destination country and currency you choose | $0.006 |
| [AliExpress product reviews](https://feedmcp.com/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `aliexpress.products.reviews.list` | An AliExpress product's buyer reviews: English translation and original text, stars, date, variant bought, buyer country, photos, helpful votes and follow-up review, 20 a page, page by page | $0.006 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all AliExpress endpoints and their prices" (free)
- "Call `aliexpress.products.search` and summarize the results in a Markdown table, capping max_price at $0.006"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the AliExpress MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.006/call with failed calls free.

### Does the AliExpress MCP server require my own AliExpress login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the AliExpress MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [AliExpress HTTP API docs](https://feedmcp.com/apis/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
