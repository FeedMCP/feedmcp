---
title: "Xianyu (Goofish) MCP Server: 4 Endpoints for AI Agents | FeedMCP"
description: "Xianyu (Goofish) remote MCP server for Claude Code, Cursor & Codex: 4 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/xianyu/"
---
[MCP](../mcp.md) / [Xianyu (Goofish)](../apis/xianyu.md)


# Xianyu (Goofish) MCP Server: Let Claude, Cursor & AI Agents Read Xianyu (Goofish) Data

Connect the **Xianyu (Goofish) MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **4 Xianyu (Goofish) public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no Xianyu (Goofish) login or cookies needed.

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

## 2. All 4 Xianyu (Goofish) endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Xianyu listing search](https://feedmcp.com/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xianyu.products.search` | Search second-hand listings on Xianyu (Goofish): title, price, location, how many want it, labels, posting time, seller name and image, by newest or price, with a price range, 20 a page, page by page | $0.025 |
| [Xianyu listing](https://feedmcp.com/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xianyu.products.get` | One Xianyu (Goofish) listing: title, description, price, condition, sold or not, wants, views and favorites, location, shipping fee, posting time, images, attributes, and how many items the seller lists and has sold | $0.025 |
| [Xianyu seller listings](https://feedmcp.com/apis/xianyu/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xianyu.sellers.products.list` | What one Xianyu (Goofish) seller has for sale: title, price, wants, free shipping or not, condition and other labels, image, and how many items are listed in all, 10 a page, up to 20 pages | $0.003 |
| [Xianyu trending searches](https://feedmcp.com/apis/xianyu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xianyu.trends.list` | The trending searches on Xianyu (Goofish) right now, about 10, with rank; feed them straight into product search | $0.003 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Xianyu (Goofish) endpoints and their prices" (free)
- "Call `xianyu.products.search` and summarize the results in a Markdown table, capping max_price at $0.025"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Xianyu (Goofish) MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Does the Xianyu (Goofish) MCP server require my own Xianyu (Goofish) login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Xianyu (Goofish) MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Xianyu (Goofish) HTTP API docs](https://feedmcp.com/apis/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
