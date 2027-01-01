---
title: "Google Search MCP Server: Google Rankings for AI Agents | FeedMCP"
description: "Google Search remote MCP server for Claude Code, Cursor & Codex: 3 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/google_search/"
---
[MCP](../mcp.md) / [Google Search](../apis/google_search.md)


# Google Search MCP Server: Let Claude, Cursor & AI Agents Check Rankings

Connect the **Google Search MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **3 Google Search endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no Google account needed.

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

## 2. All 3 Google Search endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Google search results](https://feedmcp.com/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google_search.results.search` | Organic Google results for a keyword: position, title, address, snippet, site name and date, by country, language, device and time range. 10 to 30 in one call and up to position 100 page by page. Use it to check rankings and watch competitors | $0.003 |
| [Google related questions and searches](https://feedmcp.com/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google_search.keywords.related.list` | The People Also Ask questions and related searches on the Google results page for a keyword, by country, language and device. Use them for FAQs, topics and long-tail keywords | $0.003 |
| [Google keyword search volume in bulk](https://feedmcp.com/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google_search.keywords.volume.list` | US monthly Google search volume for up to 1,000 keywords in one call, with the last 12 months. One price per call, so more keywords cost less each; for up to 100, seo.keywords.metrics.list is cheaper and adds difficulty and bids | $0.2511 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Google Search endpoints and their prices" (free)
- "List the top 30 Google results for running shoes in the US, with site and title"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Google Search MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Do I need a Google account?

No. A FeedMCP API key is all you need.

### Which AI clients work with the Google Search MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Google Search HTTP API docs](https://feedmcp.com/apis/google_search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/google_search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
