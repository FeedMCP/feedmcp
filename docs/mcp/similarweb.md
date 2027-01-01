---
title: "Similarweb MCP Server: Website Traffic for AI Agents | FeedMCP"
description: "Similarweb remote MCP server for Claude Code, Cursor & Codex: 3 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/similarweb/"
---
[MCP](../mcp.md) / [Similarweb](../apis/similarweb.md)


# Similarweb MCP Server: Let Claude, Cursor & AI Agents Check Website Traffic

Connect the **Similarweb MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **3 Similarweb endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no Similarweb account needed.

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

## 2. All 3 Similarweb endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Similarweb website traffic](https://feedmcp.com/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `similarweb.sites.get` | Traffic estimate for a website: monthly visits, bounce rate, pages per visit, average visit time, global and country rank, top five countries, top three traffic sources, social sources, top search keywords, similar sites and company details | $0.006 |
| [Similarweb similar sites](https://feedmcp.com/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `similarweb.sites.similar.list` | Up to 20 websites most like a given one: domain, similarity, monthly visits, category, rank in its main country and description. Use it to find competitors | $0.003 |
| [Similarweb website audience](https://feedmcp.com/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `similarweb.sites.audience.get` | Who visits a website: gender split, age groups, the categories, topics and sites they also visit, and how its search traffic splits into organic and paid | $0.006 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Similarweb endpoints and their prices" (free)
- "Table the monthly visits, bounce rate and top five countries of nike.com, adidas.com and puma.com"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Similarweb MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Do I need a Similarweb account?

No. A FeedMCP API key is all you need.

### Which AI clients work with the Similarweb MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Similarweb HTTP API docs](https://feedmcp.com/apis/similarweb/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/similarweb/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
