---
title: "Facebook MCP Server: 7 Endpoints for AI Agents | FeedMCP"
description: "Facebook remote MCP server for Claude Code, Cursor & Codex: 7 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/facebook/"
---
[MCP](../mcp.md) / [Facebook](../apis/facebook.md)


# Facebook MCP Server: Let Claude, Cursor & AI Agents Read Facebook Data

Connect the **Facebook MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **7 Facebook public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no Facebook login or cookies needed.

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

## 2. All 7 Facebook endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Facebook page](https://feedmcp.com/apis/facebook/pages/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `facebook.pages.get` | A public page: name, photo, intro, category, website, followers and likes | $0.006 |
| [Facebook page posts](https://feedmcp.com/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `facebook.pages.posts.list` | A public page's posts: text, time, reactions, comments, shares and video views, 3 a page, page by page | $0.006 |
| [Facebook post](https://feedmcp.com/apis/facebook/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `facebook.posts.get` | One public post: text, image, author, time, reactions, comments, shares and views | $0.006 |
| [Facebook post comments](https://feedmcp.com/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `facebook.posts.comments.list` | Comments under a public post: text, time, author, reactions and reply count, 10 a page | $0.006 |
| [Facebook video transcript](https://feedmcp.com/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `facebook.posts.transcript.get` | What is said in a Facebook video post or reel, as one text; captions first, AI transcription for videos up to two minutes otherwise | $0.006 |
| [Facebook Marketplace search](https://feedmcp.com/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `facebook.marketplace.products.search` | Search Facebook Marketplace listings by keyword and city: title, price, city, posting time and image, 20 a page, page by page | $0.006 |
| [Facebook Marketplace listing](https://feedmcp.com/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `facebook.marketplace.products.get` | One Facebook Marketplace listing: title, description, price, condition, city, posting time, sold or not, delivery options, attributes, images and the seller's rating | $0.003 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Facebook endpoints and their prices" (free)
- "Call `facebook.pages.get` and summarize the results in a Markdown table, capping max_price at $0.006"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Facebook MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Does the Facebook MCP server require my own Facebook login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Facebook MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Facebook HTTP API docs](https://feedmcp.com/apis/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
