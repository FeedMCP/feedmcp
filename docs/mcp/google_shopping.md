---
title: "Google Shopping MCP Server: 4 Endpoints for AI Agents | FeedMCP"
description: "Google Shopping remote MCP server for Claude Code, Cursor & Codex: 4 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/google_shopping/"
---
[MCP](../mcp.md) / [Google Shopping](../apis/google_shopping.md)


# Google Shopping MCP Server: Let Claude, Cursor & AI Agents Read Google Shopping Data

Connect the **Google Shopping MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **4 Google Shopping public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no Google Shopping login or cookies needed.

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

## 2. All 4 Google Shopping endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Google Shopping search](https://feedmcp.com/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google_shopping.products.search` | Search Google Shopping by keyword and compare prices across stores: title, price, list price, store, rating, review count, delivery note, deal labels and image, in 42 countries and regions, filterable by price, 20–40 a page | $0.003 |
| [Google Shopping offers](https://feedmcp.com/apis/google_shopping/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google_shopping.products.offers.list` | Every store selling one Google Shopping product: price, stock, pre-owned or not, shipping, returns and a link to the store, about 13 stores on the first page and 10 on each next one, in 42 countries and regions | $0.003 |
| [Google Shopping product reviews](https://feedmcp.com/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google_shopping.products.reviews.list` | Buyer reviews of one Google Shopping product, gathered by Google from many sites: title, text, stars, approximate date, reviewer and source site, by star rating or newest first, 20 a page | $0.003 |
| [Google Shopping price history](https://feedmcp.com/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google_shopping.products.price_history.get` | How the price of one Google Shopping product moved over the past year in each store: latest, lowest and highest price with dates, and every price change, usually for 3–5 stores, in 42 countries and regions | $0.003 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Google Shopping endpoints and their prices" (free)
- "Call `google_shopping.products.search` and summarize the results in a Markdown table, capping max_price at $0.003"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Google Shopping MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Does the Google Shopping MCP server require my own Google Shopping login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Google Shopping MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Google Shopping HTTP API docs](https://feedmcp.com/apis/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
