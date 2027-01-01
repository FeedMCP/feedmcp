---
title: "Amazon MCP Server: 9 Endpoints for AI Agents | FeedMCP"
description: "Amazon remote MCP server for Claude Code, Cursor & Codex: 9 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/amazon/"
---
[MCP](../mcp.md) / [Amazon](../apis/amazon.md)


# Amazon MCP Server: Let Claude, Cursor & AI Agents Read Amazon Data

Connect the **Amazon MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **9 Amazon public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no Amazon login or cookies needed.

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

## 2. All 9 Amazon endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Amazon search](https://feedmcp.com/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `amazon.products.search` | Search Amazon products by keyword in 11 country stores: title, price, list price, rating, review count and image, 10 a page, page by page | $0.01 |
| [Amazon product](https://feedmcp.com/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `amazon.products.get` | One Amazon product by ASIN or link: title, brand, price, list price, rating, review count, stock, category, best-seller ranks, bullet points, images and seller | $0.006 |
| [Amazon price history](https://feedmcp.com/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `amazon.products.price_history.get` | How the price of an Amazon product has moved: one row a day with Buy Box, Amazon, lowest new and lowest new FBA prices, plus the lowest and highest price on record with their dates, and the current price, rating and stock, up to 10 years back | $0.025 |
| [Amazon offers](https://feedmcp.com/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `amazon.products.offers.list` | Every seller of one Amazon US product: price, condition, who ships it, delivery note, seller rating and positive feedback, and which one holds the Buy Box, about 10 at a time | $0.025 |
| [Amazon product stock](https://feedmcp.com/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `amazon.products.stock.get` | How many units the default seller of an Amazon US product has left right now: the exact count when it can be counted, a lower bound when the seller limits purchases or has 999 or more, plus the purchase limit. No title or price | $0.0087 |
| [Amazon seller products](https://feedmcp.com/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `amazon.sellers.products.list` | What an Amazon US seller has for sale: title, price, list price, rating, units bought in the past month, deal labels and image, about 16 a page, page by page | $0.003 |
| [Amazon product reviews](https://feedmcp.com/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `amazon.products.reviews.list` | The buyer reviews shown on an Amazon product page: title, text, stars, date, helpful votes and verified purchase, usually about ten | $0.006 |
| [Amazon best sellers](https://feedmcp.com/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `amazon.bestsellers.list` | The Amazon Best Sellers list of a category: rank, product, price, rating, review count and image, 20 a page, page by page | $0.006 |
| [Amazon category products](https://feedmcp.com/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `amazon.categories.products.list` | Products in an Amazon US category: title, price, rating, review count, units bought in the past month, sponsored or not, best-seller rank and image, 24 a page, page by page | $0.03 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Amazon endpoints and their prices" (free)
- "Call `amazon.products.search` and summarize the results in a Markdown table, capping max_price at $0.01"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Amazon MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Does the Amazon MCP server require my own Amazon login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Amazon MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Amazon HTTP API docs](https://feedmcp.com/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
