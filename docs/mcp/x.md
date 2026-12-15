---
title: "X (Twitter) MCP Server (Hosted OAuth 2.1, No Login): 21 Public Data Endpoints for Claude, ChatGPT & Cursor | FeedMCP"
description: "Hosted Streamable HTTP X (Twitter) MCP server (https://api.feedmcp.com/mcp) for Claude, ChatGPT, Claude Code, Cursor & Codex: 21 public endpoints from $0.0003/call via 4 compact tools. OAuth 2.1 or API key, no X (Twitter) login or cookies, failed calls free."
canonical: "https://feedmcp.com/mcp/x/"
---
[MCP](../mcp.md) / [X (Twitter)](../apis/x.md)


# X (Twitter) MCP Server: Let Claude, Cursor & AI Agents Read X (Twitter) Data

Connect the **X (Twitter) MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **21 X (Twitter) public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.0003/call**, failed calls free, no X (Twitter) login or cookies needed.

| Verification item | FeedMCP guarantee |
| --- | --- |
| Account & login requirement | Cloud-hosted requests read publicly visible data only—**no X (Twitter) login**, personal account cookies or browser automation required. See [Public-Data Compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp). |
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

## 2. All 21 X (Twitter) endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [X post search](https://feedmcp.com/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.posts.search` | Search posts by keyword, top or latest, with views, likes, reposts, replies and bookmarks | $0.005 |
| [X post](https://feedmcp.com/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.posts.get` | One post: text, media, author, views, likes, reposts, quotes, replies and bookmarks | $0.002 |
| [X post replies](https://feedmcp.com/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.posts.replies.list` | Replies under a post: text, time, author, likes and reply count | $0.002 |
| [X profile](https://feedmcp.com/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.users.get` | An account: name, username, bio, avatar, website, verification, followers, following and post count | $0.002 |
| [X account posts](https://feedmcp.com/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.users.posts.list` | An account's posts, newest first, with engagement, page by page | $0.002 |
| [X trends](https://feedmcp.com/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.trends.list` | Up to 10 current X trends for a country (or worldwide), ordered by rank | $0.009 |
| [X user followers](https://feedmcp.com/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.users.followers.list` | Accounts following a user: username, name, bio, avatar, verification, followers and following, about 70 a page, newest first | $0.002 |
| [X user following](https://feedmcp.com/apis/x/users/following/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.users.following.list` | Accounts a user follows: username, name, bio, avatar, followers and posts, about 70 a page | $0.002 |
| [X post retweeters](https://feedmcp.com/apis/x/posts/retweeters/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.posts.retweeters.list` | Accounts that retweeted a post: username, name, followers and posts, page by page | $0.002 |
| [X community](https://feedmcp.com/apis/x/communities/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.communities.get` | An X Community: name, description, banner, topic, member count and rules | $0.002 |
| [X community members](https://feedmcp.com/apis/x/communities/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.communities.members.list` | Members of a community (the first batch, about 20): username, name, avatar and verification | $0.002 |
| [X community posts](https://feedmcp.com/apis/x/communities/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.communities.posts.list` | A community's posts, top or latest, with views, likes, replies, reposts and quotes, page by page | $0.002 |
| [X list posts](https://feedmcp.com/apis/x/lists/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.lists.posts.list` | Posts from everyone on an X List, newest first, about 100 a page, page by page | $0.002 |
| [X list members](https://feedmcp.com/apis/x/lists/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.lists.members.list` | Accounts on an X List: username, name, bio, followers and posts, about 20 a page | $0.002 |
| [X list followers](https://feedmcp.com/apis/x/lists/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.lists.followers.list` | Accounts following an X List: username, name, followers and posts, about 20 a page | $0.002 |
| [X post quotes](https://feedmcp.com/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.posts.quotes.list` | Posts that quote a post: text, author, time, views, likes, replies and reposts, about 20 a page, newest first | $0.0003 per item ($0.0003–0.006 a call) |
| [X user mentions](https://feedmcp.com/apis/x/users/mentions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.users.mentions.list` | Posts that mention an account: text, author, time and engagement, about 20 a page, newest first | $0.0003 per item ($0.0003–0.006 a call) |
| [X thread](https://feedmcp.com/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.posts.thread.list` | The whole conversation around a post: what it replies to and the replies below it; X decides the page size (often 20–40, at most 50) | $0.0003 per item ($0.0003–0.015 a call) |
| [X article](https://feedmcp.com/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.posts.article.get` | The X Article (long-form post) a post shares: title, full text, cover, author, views, likes, replies and quotes | $0.002 |
| [X account search](https://feedmcp.com/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.users.search` | Find X accounts by keyword: username, name, bio, avatar, verification, followers and posts, about 20 a page | $0.0004 per item ($0.0004–0.008 a call) |
| [X video transcript](https://feedmcp.com/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `x.posts.transcript.get` | What is said in the video of an X post, as one text; AI transcription, videos up to two minutes | $0.006 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all X (Twitter) endpoints and their prices" (free)
- "Call `x.posts.search` and summarize the results in a Markdown table, capping max_price at $0.005"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the X (Twitter) MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.0003/call with failed calls free.

### Does the X (Twitter) MCP server require my own X (Twitter) login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the X (Twitter) MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [X (Twitter) HTTP API docs](https://feedmcp.com/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
