---
title: "Pinduoduo MCP Server: 3 Endpoints for AI Agents | FeedMCP"
description: "Pinduoduo remote MCP server for Claude Code, Cursor & Codex: 3 endpoints from $0.0093/call, set up with one command."
canonical: "https://feedmcp.com/mcp/pinduoduo/"
---
[MCP](../mcp.md) / [Pinduoduo](../apis/pinduoduo.md)


# Pinduoduo MCP Server: Let Claude, Cursor & AI Agents Read Pinduoduo Data

Connect the **Pinduoduo MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **3 Pinduoduo public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.0093/call**, failed calls free, no Pinduoduo login or cookies needed.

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

## 2. All 3 Pinduoduo endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Pinduoduo product search](https://feedmcp.com/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `pinduoduo.products.search` | Search Pinduoduo products by keyword: title, group-buy price, price after coupons, units sold, stock, shop, labels and image, by sales or price, 20 a page, up to 10 pages | $0.025 |
| [Pinduoduo subsidy check](https://feedmcp.com/apis/pinduoduo/products/subsidy/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `pinduoduo.products.subsidy.list` | Whether each of a batch of Pinduoduo products is in the 10-billion subsidy programme (百亿补贴) right now, up to 50 in one call at one price. Only yes or no, without title or price | $0.0093 |
| [Pinduoduo shop products](https://feedmcp.com/apis/pinduoduo/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `pinduoduo.shops.products.list` | What a Pinduoduo shop sells: title, group-buy price, list price and image, up to 20 a page, page by page | $0.025 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Pinduoduo endpoints and their prices" (free)
- "Call `pinduoduo.products.search` and summarize the results in a Markdown table, capping max_price at $0.025"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Pinduoduo MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.0093/call with failed calls free.

### Does the Pinduoduo MCP server require my own Pinduoduo login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Pinduoduo MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Pinduoduo HTTP API docs](https://feedmcp.com/apis/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
