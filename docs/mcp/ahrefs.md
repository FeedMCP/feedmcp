---
title: "Ahrefs MCP Server: DR, Backlinks & Keywords for AI Agents | FeedMCP"
description: "Ahrefs remote MCP server for Claude Code, Cursor & Codex: 4 endpoints from $0.0086/call, set up with one command."
canonical: "https://feedmcp.com/mcp/ahrefs/"
---
[MCP](../mcp.md) / [Ahrefs](../apis/ahrefs.md)


# Ahrefs Data MCP Server: Let Claude, Cursor & AI Agents Check DR and Backlinks

Connect the **Ahrefs MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **4 Ahrefs endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.0086/call**, failed calls free, no Ahrefs account needed.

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

## 2. All 4 Ahrefs endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Ahrefs website overview](https://feedmcp.com/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ahrefs.domains.get` | Ahrefs figures for a website: Domain Rating (DR), monthly organic traffic, what that traffic would cost in ads, backlinks and referring domains | $0.0116 |
| [Ahrefs backlinks](https://feedmcp.com/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ahrefs.domains.backlinks.list` | The top 20 links to a website: source page and title, target page, anchor text and the Domain Rating (DR) of the source site | $0.0233 |
| [Ahrefs keyword difficulty](https://feedmcp.com/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ahrefs.keywords.get` | Ahrefs figures for one keyword: Keyword Difficulty (KD, 0–100), monthly searches, cost per click and about how many referring domains it takes to reach the top 10 | $0.0124 |
| [Ahrefs keyword ideas](https://feedmcp.com/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `ahrefs.keywords.related.list` | Up to 20 related keywords and 20 questions from Ahrefs for a seed keyword, each with a search volume range and a difficulty band | $0.0086 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Ahrefs endpoints and their prices" (free)
- "Table the DR and backlinks of these 10 websites, highest DR first"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Ahrefs MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.0086/call with failed calls free.

### Do I need an Ahrefs account?

No. A FeedMCP API key is all you need.

### Which AI clients work with the Ahrefs MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Ahrefs HTTP API docs](https://feedmcp.com/apis/ahrefs/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/ahrefs/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
