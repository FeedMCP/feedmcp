---
title: "YouTube MCP Server: 8 Endpoints for AI Agents | FeedMCP"
description: "YouTube remote MCP server for Claude Code, Cursor & Codex: 8 endpoints from $0.002/call, set up with one command."
canonical: "https://feedmcp.com/mcp/youtube/"
---
[MCP](../mcp.md) / [YouTube](../apis/youtube.md)


# YouTube MCP Server: Let Claude, Cursor & AI Agents Read YouTube Data

Connect the **YouTube MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude Code, Cursor, Codex or Windsurf in one command and query **8 YouTube public data endpoints** in plain language. From **$0.002/call**, failed calls free, no YouTube login or cookies needed.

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

## 2. All 8 YouTube endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [YouTube video search](https://feedmcp.com/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.videos.search` | Search videos by keyword, within an upload window, language and country | $0.002 |
| [YouTube video](https://feedmcp.com/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.videos.get` | One video: title, description, keywords, duration, channel, views, likes, comments and publish time | $0.002 |
| [YouTube video comments](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.videos.comments.list` | Comments under a video: text, time, commenter, likes and replies, top or newest first | $0.002 |
| [YouTube channel](https://feedmcp.com/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.channels.get` | A channel: name, description, avatar, country, verification, subscribers, videos and total views | $0.002 |
| [YouTube channel videos](https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.channels.videos.list` | A channel's videos, newest first, with view counts, page by page | $0.002 |
| [YouTube comment replies](https://feedmcp.com/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.videos.comments.replies.list` | Replies under one YouTube comment: text, time, author and likes, page by page | $0.002 |
| [YouTube channel search](https://feedmcp.com/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.channels.search` | Find YouTube channels by keyword: UC… channel ID, name, @handle, description, avatar and subscribers, 20 a page | $0.002 |
| [YouTube transcript](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `youtube.videos.transcript.get` | The full transcript of a YouTube video with timed segments, in a language of your choice; uses YouTube captions, any length | $0.006 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all YouTube endpoints and their prices" (free)
- "Call `youtube.videos.search` and summarize the results in a Markdown table, capping max_price at $0.002"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the YouTube MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.002/call with failed calls free.

### Does the YouTube MCP server require my own YouTube login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the YouTube MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [YouTube HTTP API docs](https://feedmcp.com/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
