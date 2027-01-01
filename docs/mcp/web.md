---
title: "Web Page Checks MCP Server: SEO Audits & Speed Tests for AI Agents | FeedMCP"
description: "Web Page Checks remote MCP server for Claude Code, Cursor & Codex: 2 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/web/"
---
[MCP](../mcp.md) / [Web Page Checks](../apis/web.md)


# Web Page Checks MCP Server: Let Claude, Cursor & AI Agents Audit SEO and Speed

Connect the **Web Page Checks MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **2 Web Page Checks endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no site verification needed.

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

## 2. All 2 Web Page Checks endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Web page SEO audit](https://feedmcp.com/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `web.pages.audit.get` | Check the SEO of one web page: whether it can be indexed, title and description, canonical, h1, image alt text, link counts, structured data, social cards, hreflang, and whether robots.txt blocks Google or the crawlers of ChatGPT, Claude and Perplexity, with a list of issues by severity | $0.003 |
| [Web page speed test](https://feedmcp.com/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `web.pages.speed.get` | Test a web page live with Google Lighthouse: scores for performance, accessibility, best practices and SEO, load timings such as LCP, CLS and TBT, page weight, and the audits it fails. Mobile or desktop, usually a little over a minute | $0.0155 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Web Page Checks endpoints and their prices" (free)
- "Check the SEO of this page and list what to fix, worst first"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Web Page Checks MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Do I have to own the site?

No. Only public pages are read, so competitor pages work too.

### Which AI clients work with the Web Page Checks MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Web Page Checks HTTP API docs](https://feedmcp.com/apis/web/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/web/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
