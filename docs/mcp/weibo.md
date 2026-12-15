---
title: "Weibo MCP Server: 8 Endpoints for AI Agents | FeedMCP"
description: "Weibo remote MCP server for Claude Code, Cursor & Codex: 8 endpoints from $0.002/call, set up with one command."
canonical: "https://feedmcp.com/mcp/weibo/"
---
[MCP](../mcp.md) / [Weibo](../apis/weibo.md)


# Weibo MCP Server: Let Claude, Cursor & AI Agents Read Weibo Data

Connect the **Weibo MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **8 Weibo public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.002/call**, failed calls free, no Weibo login or cookies needed.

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

## 2. All 8 Weibo endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Weibo trending searches](https://feedmcp.com/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `weibo.trends.list` | The top 50 Weibo trending searches right now: rank, heat and label, overall or by category | $0.002 |
| [Weibo post](https://feedmcp.com/apis/weibo/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `weibo.posts.get` | One Weibo post: full text, time, author, reposts, comments and likes | $0.002 |
| [Weibo post comments](https://feedmcp.com/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `weibo.posts.comments.list` | Comments under a Weibo post: text, time, commenter and likes, page by page | $0.002 |
| [Weibo user profile](https://feedmcp.com/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `weibo.users.get` | A user: name, bio, avatar, verification, followers, following and posts | $0.002 |
| [Weibo user posts](https://feedmcp.com/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `weibo.users.posts.list` | A user's posts, newest first, page by page | $0.002 |
| [Weibo realtime search](https://feedmcp.com/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `weibo.posts.search` | Search the latest Weibo posts by keyword, page by page | $0.003 |
| [Weibo comment replies](https://feedmcp.com/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `weibo.comments.replies.list` | Replies under one Weibo comment: text, time, author and likes, page by page | $0.002 |
| [Weibo account search](https://feedmcp.com/apis/weibo/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `weibo.users.search` | Find Weibo accounts by keyword: UID, name, avatar, profile link and followers, 20 a page | $0.002 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Weibo endpoints and their prices" (free)
- "Call `weibo.trends.list` and summarize the results in a Markdown table, capping max_price at $0.002"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Weibo MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.002/call with failed calls free.

### Does the Weibo MCP server require my own Weibo login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Weibo MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Weibo HTTP API docs](https://feedmcp.com/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
