---
title: "Shopee MCP Server: 3 Endpoints for AI Agents | FeedMCP"
description: "Shopee remote MCP server for Claude Code, Cursor & Codex: 3 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/shopee/"
---
[MCP](../mcp.md) / [Shopee](../apis/shopee.md)


# Shopee MCP Server: Let Claude, Cursor & AI Agents Read Shopee Data

Connect the **Shopee MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **3 Shopee public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no Shopee login or cookies needed.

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

## 2. All 3 Shopee endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Shopee search](https://feedmcp.com/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `shopee.products.search` | Search Shopee products by keyword: title, price, image and location, in 8 stores (Singapore, Malaysia, Thailand, Philippines, Vietnam, Indonesia, Taiwan and Brazil), with price range and order; returns the first 20. Units sold and rating are missing in most stores; Brazil has them | $0.0099 |
| [Shopee product content](https://feedmcp.com/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `shopee.products.get` | One Shopee product: title, description, brand, category, which variants are in stock, attributes, images, video and the shop (rating, followers, number of products), in 9 country stores. No price or units sold: use the search for prices | $0.003 |
| [Shopee product reviews](https://feedmcp.com/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `shopee.products.reviews.list` | A Shopee product's buyer reviews: stars, text, date, variant bought, photos, video and the seller's reply, about 20 a page, page by page. They run from 5 stars down to 1, so use rating to read the bad ones; many buyers leave stars without text | $0.0203 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Shopee endpoints and their prices" (free)
- "Call `shopee.products.search` and summarize the results in a Markdown table, capping max_price at $0.0099"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Shopee MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Does the Shopee MCP server require my own Shopee login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Shopee MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Shopee HTTP API docs](https://feedmcp.com/apis/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
