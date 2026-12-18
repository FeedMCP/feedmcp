---
title: "WeChat Search MCP Server: 3 Endpoints for AI Agents | FeedMCP"
description: "WeChat Search remote MCP server for Claude Code, Cursor & Codex: 3 endpoints from $0.03/call, set up with one command."
canonical: "https://feedmcp.com/mcp/wechat/"
---
[MCP](../mcp.md) / [WeChat Search](../apis/wechat.md)


# WeChat Search MCP Server: Let Claude, Cursor & AI Agents Read WeChat Search Data

Connect the **WeChat Search MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **3 WeChat Search public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.03/call**, failed calls free, no WeChat Search login or cookies needed.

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

Need an API key? Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) for **$0.10 free trial credit** (no card) and create a spend-capped key for your agent. For WorkBuddy, DeepSeek, ChatGPT, Windsurf, Dify, n8n and OpenClaw, see all [12 AI client guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

## 2. All 3 WeChat Search endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [WeChat account search](https://feedmcp.com/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat.accounts.search` | Find WeChat Official Accounts, service accounts, Channels accounts and mini programs by keyword through WeChat Search: ID, WeChat ID, name, bio, avatar, verified owner and type, optionally one type only | $0.03 ($0.05 on automatic fallback) |
| [WeChat Index](https://feedmcp.com/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat.index.history` | A keyword’s WeChat Index for each of the last 30 days (WeChat’s score of attention across search, articles, Moments and more) | $0.22 |
| [WeChat Search suggestions](https://feedmcp.com/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat.keywords.related` | The suggestions WeChat Search lists as a keyword is typed, about 10, in the order shown | $0.22 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all WeChat Search endpoints and their prices" (free)
- "Call `wechat.accounts.search` and summarize the results in a Markdown table, capping max_price at $0.03"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the WeChat Search MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.03/call with failed calls free.

### Does the WeChat Search MCP server require my own WeChat Search login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the WeChat Search MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [WeChat Search HTTP API docs](https://feedmcp.com/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
