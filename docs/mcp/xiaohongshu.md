---
title: "Xiaohongshu (RedNote) MCP Server: 25 Endpoints for AI Agents | FeedMCP"
description: "Xiaohongshu (RedNote) remote MCP server for Claude Code, Cursor & Codex: 25 endpoints from $0.0086/call, set up with one command."
canonical: "https://feedmcp.com/mcp/xiaohongshu/"
---
[MCP](../mcp.md) / [Xiaohongshu (RedNote)](../apis/xiaohongshu.md)


# Xiaohongshu (RedNote) MCP Server: Let Claude, Cursor & AI Agents Read Xiaohongshu (RedNote) Data

Connect the **Xiaohongshu (RedNote) MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **25 Xiaohongshu (RedNote) public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.0086/call**, failed calls free, no Xiaohongshu (RedNote) login or cookies needed.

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

## 2. All 25 Xiaohongshu (RedNote) endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu note](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.notes.get` | One note: title, text, tags, cover, author, and its likes, saves, comments and shares | $0.03 ($0.07 / $0.10 on automatic fallback) |
| [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.notes.comments.list` | Comments under a note: text, time, commenter, likes and reply count, page by page | $0.03 ($0.07 / $0.10 on automatic fallback) |
| [Xiaohongshu creator profile](https://feedmcp.com/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.users.get` | A creator: name, RED ID, bio, avatar, followers, following and likes received | $0.03 |
| [Xiaohongshu creator notes](https://feedmcp.com/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.users.notes.list` | A creator's notes, newest first, page by page | $0.03 |
| [Xiaohongshu note search](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.notes.search` | Search notes by keyword, ordered by relevance, newest or most liked, within a time range | $0.04 ($0.05 / $0.07 / $0.09 / $0.10 / $0.12 on automatic fallback) |
| [Xiaohongshu comment replies](https://feedmcp.com/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.notes.comments.replies.list` | Replies under one Xiaohongshu comment: text, time, author and likes, page by page | $0.03 |
| [Xiaohongshu account search](https://feedmcp.com/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.users.search` | Find Xiaohongshu accounts by keyword: user ID, RED ID, name, bio, avatar, verification and followers, 20 a page | $0.03 |
| [PGY blogger search](https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.pgy.creators.search` | Find Xiaohongshu bloggers on PGY by note content or name: followers, picture and video rates, read and engagement medians, cost per read, video completion and follower growth, 20 a page | $0.06 |
| [PGY blogger profile](https://feedmcp.com/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.pgy.creators.get` | A blogger on PGY: name, RED ID, location, tags, followers, likes and saves, sponsored notes, picture and video rates and agency | $0.06 |
| [PGY blogger overview](https://feedmcp.com/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.pgy.creators.metrics` | PGY’s core figures for a blogger: impression, read and engagement medians, expected CPM, CPE and cost per read for pictures and videos, 30-day follower growth and response rate | $0.06 |
| [PGY blogger note performance](https://feedmcp.com/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.pgy.creators.performance` | How a blogger’s notes did over 30 days: median impressions, reads, engagements, likes, saves, comments and shares, engagement rate, video completion, 3-second picture views and share of notes over 100 and 1,000 likes | $0.06 |
| [PGY blogger daily figures](https://feedmcp.com/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.pgy.creators.costs.history` | A blogger’s impressions, reads, engagements, CPM, CPE and CPV for each of the last 30 days | $0.06 |
| [PGY blogger follower profile](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.pgy.creators.followers.get` | Who follows a blogger: gender, age, province, city, device and interests, with shares | $0.06 |
| [PGY blogger follower quality](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.pgy.creators.followers.metrics` | A blogger’s followers over 30 days: gained, active, engaged, reading and paying followers, with rates | $0.06 |
| [PGY blogger follower history](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.pgy.creators.followers.history` | A blogger’s follower count for each of the last 30 days | $0.06 |
| [PGY blogger notes](https://feedmcp.com/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.pgy.creators.notes.list` | Eight of a blogger’s notes (newest, most read or most engaged) with PGY’s impressions, reads, engagements and saves, plus the brand behind sponsored ones | $0.06 |
| [PGY similar bloggers](https://feedmcp.com/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.pgy.creators.similar.list` | Bloggers PGY recommends as similar: followers and picture and video rates, 4 a page | $0.06 |
| [PGY note figures](https://feedmcp.com/apis/xiaohongshu/pgy/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.pgy.notes.get` | The figures PGY shows a brand for one note: title, text, impressions, reads, likes, saves, comments and shares | $0.06 |
| [PGY trending notes](https://feedmcp.com/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.pgy.notes.trending` | PGY’s content square boards (Xiaohongshu hot, product seeding, e-commerce, PGY collaborations and more), over the last 3–30 days, with reads, likes, saves and comments | $0.06 |
| [PGY keyword overview](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.pgy.keywords.metrics` | A keyword on Xiaohongshu over 30 days: search index, notes, creators, impressions, reads and engagements, with change on the previous period | $0.06 |
| [PGY keyword daily index](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.pgy.keywords.history` | A keyword’s search index, notes, creators, impressions, reads and engagements for each day of about the last three months | $0.06 |
| [PGY related keywords](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.pgy.keywords.related` | What people search on Xiaohongshu before and after a keyword, with each word’s search index, for topic ideas. Niche words may have none; an empty list is not charged | $0.06 |
| [Xiaohongshu shop product search](https://feedmcp.com/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.shop.products.search` | Search products in the Xiaohongshu (RedNote) shop: title, price, list price, units sold, stock, shop and image, about 20 a page, page by page | $0.025 |
| [Xiaohongshu shop product](https://feedmcp.com/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.shop.products.get` | One Xiaohongshu shop product: title, price, list price, units sold, price and availability of each variant, attributes, images, promotions, and the shop's rating and total sales | $0.025 |
| [Xiaohongshu product reviews](https://feedmcp.com/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `xiaohongshu.shop.products.reviews.list` | A Xiaohongshu product's buyer reviews: text, stars, date, variant bought, photos, impression tags, likes and replies, 20 a page, page by page | $0.0086 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Xiaohongshu (RedNote) endpoints and their prices" (free)
- "Call `xiaohongshu.notes.get` and summarize the results in a Markdown table, capping max_price at $0.03"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Xiaohongshu (RedNote) MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.0086/call with failed calls free.

### Does the Xiaohongshu (RedNote) MCP server require my own Xiaohongshu (RedNote) login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Xiaohongshu (RedNote) MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Xiaohongshu (RedNote) HTTP API docs](https://feedmcp.com/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
