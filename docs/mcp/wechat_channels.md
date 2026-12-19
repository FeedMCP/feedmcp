---
title: "WeChat Channels MCP Server: 7 Endpoints for AI Agents | FeedMCP"
description: "WeChat Channels remote MCP server for Claude Code, Cursor & Codex: 7 endpoints from $0.025/call, set up with one command."
canonical: "https://feedmcp.com/mcp/wechat_channels/"
---
[MCP](../mcp.md) / [WeChat Channels](../apis/wechat_channels.md)


# WeChat Channels MCP Server: Let Claude, Cursor & AI Agents Read WeChat Channels Data

Connect the **WeChat Channels MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **7 WeChat Channels public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.025/call**, failed calls free, no WeChat Channels login or cookies needed.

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

## 2. All 7 WeChat Channels endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [WeChat Channels profile](https://feedmcp.com/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat_channels.users.get` | A Channels account: name, bio, avatar, region, verification and video count | $0.03 |
| [WeChat Channels account videos](https://feedmcp.com/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat_channels.users.videos.list` | An account's videos, newest first, with likes, saves, forwards and comments, page by page | $0.03 |
| [WeChat Channels video](https://feedmcp.com/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat_channels.videos.get` | One video: caption, cover, duration, author, likes, saves, forwards and comments | $0.03 |
| [WeChat Channels video comments](https://feedmcp.com/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat_channels.videos.comments.list` | Comments under a video: text, time, commenter, region and likes, page by page | $0.03 |
| [WeChat Channels video search](https://feedmcp.com/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat_channels.videos.search` | Search WeChat Channels videos through WeChat Search: caption, author, time, length and cover, by latest or hottest, time posted and length, page by page | $0.03 ($0.11 on automatic fallback) |
| [WeChat Channels comment replies](https://feedmcp.com/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat_channels.videos.comments.replies.list` | Replies under one WeChat Channels comment: text, time, author and likes, page by page | $0.025 |
| [WeChat Channels live replays](https://feedmcp.com/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `wechat_channels.users.live_replays.list` | A Channels account’s live replays: title, start time, length, cover, likes, comments, shares and saves, page by page | $0.09 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all WeChat Channels endpoints and their prices" (free)
- "Call `wechat_channels.users.get` and summarize the results in a Markdown table, capping max_price at $0.03"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the WeChat Channels MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.025/call with failed calls free.

### Does the WeChat Channels MCP server require my own WeChat Channels login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the WeChat Channels MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [WeChat Channels HTTP API docs](https://feedmcp.com/apis/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
