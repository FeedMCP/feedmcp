---
title: "Zhihu MCP Server: 10 Endpoints for AI Agents | FeedMCP"
description: "Zhihu remote MCP server for Claude Code, Cursor & Codex: 10 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/zhihu/"
---
[MCP](../mcp.md) / [Zhihu](../apis/zhihu.md)


# Zhihu MCP Server: Let Claude, Cursor & AI Agents Read Zhihu Data

Connect the **Zhihu MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **10 Zhihu public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no Zhihu login or cookies needed.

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

## 2. All 10 Zhihu endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Zhihu search](https://feedmcp.com/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `zhihu.posts.search` | Search Zhihu answers and articles by keyword, with upvotes and comments | $0.003 |
| [Zhihu hot list](https://feedmcp.com/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `zhihu.trends.list` | The questions on the Zhihu hot list right now, with heat | $0.003 |
| [Zhihu question](https://feedmcp.com/apis/zhihu/questions/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `zhihu.questions.get` | One question: title, description, topics, answers, followers, views and comments | $0.003 |
| [Zhihu question answers](https://feedmcp.com/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `zhihu.questions.answers.list` | Answers to a question: full text, author, upvotes, comments and saves, default or newest order | $0.003 |
| [Zhihu answer](https://feedmcp.com/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `zhihu.answers.get` | One answer: full text, author, its question, and when it was posted and edited | $0.003 |
| [Zhihu answer comments](https://feedmcp.com/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `zhihu.answers.comments.list` | Comments under an answer: text, time, commenter, likes and replies, page by page | $0.003 |
| [Zhihu profile](https://feedmcp.com/apis/zhihu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `zhihu.users.get` | A user: name, headline, avatar, badges, followers, answers, articles and upvotes received | $0.003 |
| [Zhihu user answers](https://feedmcp.com/apis/zhihu/users/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `zhihu.users.answers.list` | A user's answers, newest first, with upvotes and comments, page by page | $0.003 |
| [Zhihu comment replies](https://feedmcp.com/apis/zhihu/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `zhihu.comments.replies.list` | Replies under one Zhihu comment: text, time, author and likes, page by page | $0.003 |
| [Zhihu account search](https://feedmcp.com/apis/zhihu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `zhihu.users.search` | Find Zhihu accounts by keyword: user token, name, headline, avatar, followers, upvotes, answers and articles, 20 a page | $0.003 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Zhihu endpoints and their prices" (free)
- "Call `zhihu.posts.search` and summarize the results in a Markdown table, capping max_price at $0.003"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Zhihu MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Does the Zhihu MCP server require my own Zhihu login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Zhihu MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Zhihu HTTP API docs](https://feedmcp.com/apis/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
