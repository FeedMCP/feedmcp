---
title: "Google Trends MCP Server: Keyword Research for AI Agents | FeedMCP"
description: "Google Trends remote MCP server for Claude Code, Cursor & Codex: 6 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/google_trends/"
---
[MCP](../mcp.md) / [Google Trends](../apis/google_trends.md)


# Google Trends MCP Server: Let Claude, Cursor & AI Agents Research Keywords

Connect the **Google Trends MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **6 Google Trends endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no Google account needed.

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

## 2. All 6 Google Trends endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Google Trends interest over time](https://feedmcp.com/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google_trends.keywords.history.get` | How interest in a keyword moves over time on a scale of 0 to 100, from the past hour back to 2004, by country. Use it to spot seasons and see whether a keyword is rising or falling | $0.0062 |
| [Google Trends comparison](https://feedmcp.com/apis/google_trends/keywords/compare/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google_trends.keywords.compare.list` | Compare search interest in 2 to 5 keywords on one scale: a series for each, where 100 is the highest point of any of them, from the past hour back to 2004, by country | $0.0062 |
| [Google autocomplete suggestions](https://feedmcp.com/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google_trends.suggestions.list` | What Google suggests in the search box as you type a keyword, up to 10, for web, images, news, YouTube or shopping search, by country and language. Use it to find long-tail keywords | $0.003 |
| [Google trending searches](https://feedmcp.com/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google_trends.trending.list` | The 10 searches rising on Google right now in a country or region: approximate volume, when it started and the related news with links, in 52 countries and regions | $0.003 |
| [Google Trends interest by region](https://feedmcp.com/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google_trends.keywords.regions.list` | Which countries search for a keyword most, or which states and provinces once you pick a country; pass up to five keywords to see which one each place searches more. From the past day to five years | $0.003 |
| [Google Trends related queries](https://feedmcp.com/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google_trends.keywords.related.list` | What people who search for a keyword also search for: up to 25 top queries with relative interest and up to 25 rising ones with their growth, by country, period and search type. Use it to find new keywords and topics | $0.003 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Google Trends endpoints and their prices" (free)
- "How has interest in "air fryer" moved over five years, and which months peak?"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Google Trends MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Do I need a Google account?

No. A FeedMCP API key is all you need.

### Which AI clients work with the Google Trends MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Google Trends HTTP API docs](https://feedmcp.com/apis/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
