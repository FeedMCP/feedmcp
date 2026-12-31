---
title: "eBay MCP Server: 3 Endpoints for AI Agents | FeedMCP"
description: "eBay remote MCP server for Claude Code, Cursor & Codex: 3 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/ebay/"
---
[MCP](../mcp.md) / [eBay](../apis/ebay.md)


# eBay MCP Server: Let Claude, Cursor & AI Agents Read eBay Data

Connect the **eBay MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **3 eBay public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no eBay login or cookies needed.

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

## 2. All 3 eBay endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [eBay search](https://feedmcp.com/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ebay.products.search` | Search live eBay listings on 13 country sites: title, price, condition, shipping, seller and image, filterable by condition and price, 20 a page, page by page | $0.006 |
| [eBay sold listings](https://feedmcp.com/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ebay.products.sold.search` | What recently sold on eBay for a keyword: sold price, shipping, sale date, condition, seller and image, on 13 country sites, looking back as many days as you set, 20 a page, page by page | $0.006 |
| [eBay item](https://feedmcp.com/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ebay.products.get` | One eBay item: title, price, condition, Buy It Now or auction, stock, units sold, brand, category, item specifics, images, location, shipping, and the seller's feedback score and positive rate | $0.003 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all eBay endpoints and their prices" (free)
- "Call `ebay.products.search` and summarize the results in a Markdown table, capping max_price at $0.006"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the eBay MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Does the eBay MCP server require my own eBay login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the eBay MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [eBay HTTP API docs](https://feedmcp.com/apis/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
