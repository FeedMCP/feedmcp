---
title: "JD.com MCP Server: 6 Endpoints for AI Agents | FeedMCP"
description: "JD.com remote MCP server for Claude Code, Cursor & Codex: 6 endpoints from $0.0038/call, set up with one command."
canonical: "https://feedmcp.com/mcp/jd/"
---
[MCP](../mcp.md) / [JD.com](../apis/jd.md)


# JD.com MCP Server: Let Claude, Cursor & AI Agents Read JD.com Data

Connect the **JD.com MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **6 JD.com public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.0038/call**, failed calls free, no JD.com login or cookies needed.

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

## 2. All 6 JD.com endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [JD.com product search](https://feedmcp.com/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `jd.products.search` | Search JD.com products by keyword: title, price, review count, positive-review rate, shop, JD-operated or not, promotion and image, 20 a page, page by page | $0.03 |
| [JD.com product](https://feedmcp.com/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `jd.products.get` | One JD.com product: title, price, brand, stock, shop, sold by JD or not, the product ID and image of every variant, and specs such as model and barcode; most also have review count, positive rate and service guarantees | $0.01 |
| [JD.com product variants](https://feedmcp.com/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `jd.products.skus.list` | One row per variant (SKU) of a JD.com product: variant name, price, flash-sale or subsidy price, in stock or not, stock, purchase limit, delivery promise, image and shop. Billed per variant returned | $0.0038 per item ($0.0038–0.076 a call) |
| [JD.com product reviews](https://feedmcp.com/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `jd.products.reviews.list` | A JD.com product's buyer reviews: text, stars, time, variant bought, images, videos and follow-up review, filterable by positive, negative, with photos or with follow-up, about 10 a page, page by page | $0.025 |
| [JD.com shop products](https://feedmcp.com/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `jd.shops.products.list` | Everything a JD.com shop sells: title, link, image, shop name and whether JD sells it itself, newest first, about 20 a page, page by page. No prices: look those up by id with the JD.com product endpoint | $0.0079 |
| [JD.com product description images](https://feedmcp.com/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `jd.products.images.get` | Every picture in the description of a JD.com product, as image links in page order, all in one call | $0.025 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all JD.com endpoints and their prices" (free)
- "Call `jd.products.search` and summarize the results in a Markdown table, capping max_price at $0.03"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the JD.com MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.0038/call with failed calls free.

### Does the JD.com MCP server require my own JD.com login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the JD.com MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [JD.com HTTP API docs](https://feedmcp.com/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
