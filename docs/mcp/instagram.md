---
title: "Instagram MCP Server: 9 Endpoints for AI Agents | FeedMCP"
description: "Instagram remote MCP server for Claude Code, Cursor & Codex: 9 endpoints from $0.002/call, set up with one command."
canonical: "https://feedmcp.com/mcp/instagram/"
---
[MCP](../mcp.md) / [Instagram](../apis/instagram.md)


# Instagram MCP Server: Let Claude, Cursor & AI Agents Read Instagram Data

Connect the **Instagram MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude Code, Cursor, Codex or Windsurf in one command and query **9 Instagram public data endpoints** in plain language. From **$0.002/call**, failed calls free, no Instagram login or cookies needed.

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

## 2. All 9 Instagram endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Instagram profile](https://feedmcp.com/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `instagram.users.get` | An account: name, username, bio, avatar, link, verification, followers and following | $0.002 |
| [Instagram account posts](https://feedmcp.com/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `instagram.users.posts.list` | An account's posts and reels, newest first, page by page | $0.003 |
| [Instagram post](https://feedmcp.com/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `instagram.posts.get` | One post or reel: caption, cover, author, likes, comments, reposts and plays | $0.003 |
| [Instagram post comments](https://feedmcp.com/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `instagram.posts.comments.list` | Comments under a post: text, time, commenter, likes and replies, newest or most popular first | $0.003 |
| [Instagram hashtag posts](https://feedmcp.com/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `instagram.hashtags.posts.list` | Top or recent posts under a hashtag, page by page | $0.003 |
| [Instagram reels search](https://feedmcp.com/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `instagram.reels.search` | Search reels by keyword, with plays, likes, comments and shares | $0.003 |
| [Instagram comment replies](https://feedmcp.com/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `instagram.posts.comments.replies.list` | Replies under one Instagram comment: text, time, author and likes, page by page | $0.003 |
| [Instagram account search](https://feedmcp.com/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `instagram.users.search` | Find Instagram accounts by keyword: username, name, avatar, verification and whether private, about 50 in one go, no further pages | $0.004 |
| [Instagram transcript](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `instagram.posts.transcript.get` | What is said in an Instagram reel or video post: full text and timed segments; AI transcription, videos up to two minutes | $0.006 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Instagram endpoints and their prices" (free)
- "Call `instagram.users.get` and summarize the results in a Markdown table, capping max_price at $0.002"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Instagram MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.002/call with failed calls free.

### Does the Instagram MCP server require my own Instagram login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Instagram MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Instagram HTTP API docs](https://feedmcp.com/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
