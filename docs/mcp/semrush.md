---
title: "Semrush MCP Server: Website & Keyword Research for AI Agents | FeedMCP"
description: "Semrush remote MCP server for Claude Code, Cursor & Codex: 2 endpoints from $0.0124/call, set up with one command."
canonical: "https://feedmcp.com/mcp/semrush/"
---
[MCP](../mcp.md) / [Semrush](../apis/semrush.md)


# Semrush Data MCP Server: Let Claude, Cursor & AI Agents Research Sites and Keywords

Connect the **Semrush MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **2 Semrush endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.0124/call**, failed calls free, no Semrush account needed.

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

## 2. All 2 Semrush endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Semrush website overview](https://feedmcp.com/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `semrush.domains.get` | Semrush figures for a website: Authority Score, monthly organic traffic and ranking keywords, traffic value, paid traffic, backlinks, referring domains, AI visibility and the 10 keywords that bring the most traffic, by country | $0.0124 |
| [Semrush keyword overview](https://feedmcp.com/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `semrush.keywords.get` | Semrush figures for one keyword: monthly searches, difficulty, cost per click, ad competition and intent, plus up to 30 related keywords and 30 questions, each with volume and difficulty, by country | $0.0124 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Semrush endpoints and their prices" (free)
- "Compare nike.com, adidas.com and puma.com in the US: organic traffic, ranking keywords and Authority Score"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Semrush MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.0124/call with failed calls free.

### Do I need a Semrush account?

No. A FeedMCP API key is all you need.

### Which AI clients work with the Semrush MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Semrush HTTP API docs](https://feedmcp.com/apis/semrush/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/semrush/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
