---
title: "1688 MCP Server: 9 Endpoints for AI Agents | FeedMCP"
description: "1688 remote MCP server for Claude Code, Cursor & Codex: 9 endpoints from $0.006/call, set up with one command."
canonical: "https://feedmcp.com/mcp/alibaba1688/"
---
[MCP](../mcp.md) / [1688](../apis/alibaba1688.md)


# 1688 MCP Server: Let Claude, Cursor & AI Agents Read 1688 Data

Connect the **1688 MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **9 1688 public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.006/call**, failed calls free, no 1688 login or cookies needed.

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

## 2. All 9 1688 endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [1688 product search](https://feedmcp.com/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `alibaba1688.products.search` | Search wholesale products on 1688: title, starting price, minimum order, units sold, repurchase rate, supplier and image, filterable by price and city, 20 a page, page by page | $0.01 |
| [1688 product](https://feedmcp.com/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `alibaba1688.products.get` | One 1688 product: title, price range, minimum order, stock, units sold, price and stock of each variant, attributes, images, ship-from city, shipping fee and supplier | $0.01 |
| [1688 product reviews](https://feedmcp.com/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `alibaba1688.products.reviews.list` | A 1688 product's buyer reviews: text, stars, time, variant and quantity bought, and photos, filterable by positive, neutral, negative, with photos or with text, up to 20 a page | $0.025 |
| [1688 image search](https://feedmcp.com/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `alibaba1688.products.image.search` | Pass the link of a product photo and get the 5 closest products on 1688: title, price, minimum order, orders, supplier and image | $0.025 |
| [1688 shop](https://feedmcp.com/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `alibaba1688.shops.get` | One 1688 shop: name, service rating, followers, years on the platform, supplier badges, buyers' impression tags and basic facts; the link of any product it sells works too | $0.006 |
| [1688 shop products](https://feedmcp.com/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `alibaba1688.shops.products.list` | What a 1688 shop sells: title, price, list price, minimum order, units sold, listing date and image, by sales, price or newest, 40 a page, up to 10 pages | $0.025 |
| [1688 factory search](https://feedmcp.com/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `alibaba1688.factories.search` | Find source factories on 1688 by product: name, city, main products, floor area, staff, years on 1688, repurchase, response and fulfilment rates, audits and certificates, rankings and a few of their products, about 20 a page, page by page | $0.025 |
| [1688 factory products](https://feedmcp.com/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `alibaba1688.factories.products.list` | What a 1688 factory sells: title, price, price by quantity, minimum order, units sold in the last year, listing date, feature tags and image, 20 a page, up to 10 pages | $0.0079 |
| [1688 factory profile](https://feedmcp.com/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `alibaba1688.factories.get` | One 1688 factory: address, founding date, staff, floor area, production lines and equipment, yearly sales, processing modes, minimum order, certificates and audits, repurchase, response and fulfilment rates, rankings and business registration | $0.006 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all 1688 endpoints and their prices" (free)
- "Call `alibaba1688.products.search` and summarize the results in a Markdown table, capping max_price at $0.01"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the 1688 MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.006/call with failed calls free.

### Does the 1688 MCP server require my own 1688 login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the 1688 MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [1688 HTTP API docs](https://feedmcp.com/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
