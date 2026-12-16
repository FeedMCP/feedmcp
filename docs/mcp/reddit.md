---
title: "Reddit MCP Server (Hosted OAuth 2.1, No Login): 6 Public Data Endpoints for Claude, ChatGPT & Cursor | FeedMCP"
description: "Hosted Streamable HTTP Reddit MCP server (https://api.feedmcp.com/mcp) for Claude, ChatGPT, Claude Code, Cursor & Codex: 6 public endpoints from $0.006/call via 4 compact tools. OAuth 2.1 or API key, no Reddit login or cookies, failed calls free."
canonical: "https://feedmcp.com/mcp/reddit/"
---
[MCP](../mcp.md) / [Reddit](../apis/reddit.md)


# Reddit MCP Server: Let Claude, Cursor & AI Agents Read Reddit Data

Connect the **Reddit MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **6 Reddit public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.006/call**, failed calls free, no Reddit login or cookies needed.

| Verification item | FeedMCP guarantee |
| --- | --- |
| Account & login requirement | Cloud-hosted requests read publicly visible data only—**no Reddit login**, personal account cookies or browser automation required. See [Public-Data Compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp). |
| Commercial use & uptime | Permitted for commercial SaaS, analytics pipelines and AI agents under our [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) and [Public-Data Compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp); live endpoint availability on the [Status page](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp). |
| Billing & spend guardrails | Pure pay-per-call (no monthly subscription); failed, timed-out or not-found calls cost `$0.00`; per-call `X-Max-Price`, per-key spend caps and 24h `Idempotency-Key`. |
| Protocols & SDKs | REST API, [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json), hosted Streamable HTTP MCP (`https://api.feedmcp.com/mcp`, 4 compact tools, OAuth 2.1 or API key), plus Python (`feedmcp-sdk`) and TypeScript (`feedmcp`) SDKs. |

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

## 2. All 6 Reddit endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Reddit post search](https://feedmcp.com/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `reddit.posts.search` | Search posts across Reddit by keyword, with score, comment count and subreddit, sorted by relevance, time or score | $0.006 |
| [Subreddit posts](https://feedmcp.com/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `reddit.subreddits.posts.list` | A subreddit's posts, hot, new, top or rising, with score and comment count | $0.006 |
| [Reddit post](https://feedmcp.com/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `reddit.posts.get` | One post: title, body, author, subreddit, score, upvote ratio and comment count | $0.006 |
| [Reddit post comments](https://feedmcp.com/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `reddit.posts.comments.list` | Top-level comments under a post: text, time, author and score, page by page | $0.006 |
| [Subreddit](https://feedmcp.com/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `reddit.subreddits.get` | A subreddit: description, icon, creation date and weekly active users | $0.006 |
| [Reddit video transcript](https://feedmcp.com/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `reddit.posts.transcript.get` | What is said in the video of a Reddit post, as one text; uses the captions Reddit makes for videos it hosts | $0.006 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Reddit endpoints and their prices" (free)
- "Call `reddit.posts.search` and summarize the results in a Markdown table, capping max_price at $0.006"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Reddit MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.006/call with failed calls free.

### Does the Reddit MCP server require my own Reddit login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Reddit MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Reddit HTTP API docs](https://feedmcp.com/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
