---
title: "WeChat Official Accounts MCP Server: 8 Endpoints for AI Agents | FeedMCP"
description: "WeChat Official Accounts remote MCP server for Claude Code, Cursor & Codex: 8 endpoints from $0.03/call, set up with one command."
canonical: "https://feedmcp.com/mcp/wechat_mp/"
---
[MCP](../mcp.md) / [WeChat Official Accounts](../apis/wechat_mp.md)


# WeChat Official Accounts MCP Server: Let Claude, Cursor & AI Agents Read WeChat Official Accounts Data

Connect the **WeChat Official Accounts MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **8 WeChat Official Accounts public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.03/call**, failed calls free, no WeChat Official Accounts login or cookies needed.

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

## 2. All 8 WeChat Official Accounts endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [WeChat article full text](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat_mp.articles.get` | One WeChat article: title, account, author, publish time, cover, digest and body text | $0.03 ($0.05 / $0.06 / $0.08 on automatic fallback) |
| [WeChat article reads and engagement](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat_mp.articles.stats` | Reads, likes, "wow"s, shares and comments of one WeChat article | $0.03 ($0.05 on automatic fallback) |
| [WeChat article comments](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat_mp.articles.comments.list` | Featured comments under a WeChat article: text, time, commenter and likes | $0.03 |
| [WeChat Official Account profile](https://feedmcp.com/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat_mp.accounts.get` | An Official Account: name, description, avatar and verified owner | $0.03 |
| [WeChat Official Account articles](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat_mp.accounts.articles.list` | An Official Account's articles: title, link, cover, digest and time, newest first, page by page | $0.03 ($0.06 on automatic fallback) |
| [WeChat article comment replies](https://feedmcp.com/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat_mp.articles.comments.replies.list` | Replies under one comment on a WeChat article, including the author’s: text, time and author | $0.03 |
| [WeChat article search](https://feedmcp.com/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat_mp.articles.search` | Search WeChat Official Account articles through WeChat Search: title, summary, account, time, cover and link, by latest or hottest and time posted, page by page | $0.03 ($0.05 / $0.11 on automatic fallback) |
| [WeChat account owner](https://feedmcp.com/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat_mp.accounts.owner.get` | Who a WeChat Official Account is registered to: company, owner type, country, verification status and date, registration date and authorised third-party services | $0.22 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all WeChat Official Accounts endpoints and their prices" (free)
- "Call `wechat_mp.articles.get` and summarize the results in a Markdown table, capping max_price at $0.03"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the WeChat Official Accounts MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.03/call with failed calls free.

### Does the WeChat Official Accounts MCP server require my own WeChat Official Accounts login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the WeChat Official Accounts MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [WeChat Official Accounts HTTP API docs](https://feedmcp.com/apis/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
