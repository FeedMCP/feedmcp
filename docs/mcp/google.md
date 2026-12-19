---
title: "Google Ads Transparency MCP Server: 3 Endpoints for AI Agents | FeedMCP"
description: "Google Ads Transparency remote MCP server for Claude Code, Cursor & Codex: 3 endpoints from $0.006/call, set up with one command."
canonical: "https://feedmcp.com/mcp/google/"
---
[MCP](../mcp.md) / [Google Ads Transparency](../apis/google.md)


# Google Ads Transparency MCP Server: Let Claude, Cursor & AI Agents Read Google Ads Transparency Data

Connect the **Google Ads Transparency MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **3 Google Ads Transparency public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.006/call**, failed calls free, no Google Ads Transparency login or cookies needed.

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

## 2. All 3 Google Ads Transparency endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Google advertiser ads](https://feedmcp.com/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google.advertisers.ads.list` | An advertiser's ads in the Google Ads Transparency Center: format (text, image, video), first and last shown, preview, 40 a page; filter by country and format | $0.006 |
| [Google ad](https://feedmcp.com/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google.ads.get` | One ad in the Google Ads Transparency Center: headline, description, image, format, countries and first and last shown | $0.006 |
| [Google advertiser search](https://feedmcp.com/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `google.advertisers.search` | Find advertisers in the Google Ads Transparency Center by name: advertiser ID, name, country and roughly how many ads, up to 10 | $0.006 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Google Ads Transparency endpoints and their prices" (free)
- "Call `google.advertisers.ads.list` and summarize the results in a Markdown table, capping max_price at $0.006"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Google Ads Transparency MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.006/call with failed calls free.

### Does the Google Ads Transparency MCP server require my own Google Ads Transparency login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Google Ads Transparency MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Google Ads Transparency HTTP API docs](https://feedmcp.com/apis/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
