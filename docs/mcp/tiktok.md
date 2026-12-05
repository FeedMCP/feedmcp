---
title: "TikTok MCP Server: 15 Endpoints for AI Agents | FeedMCP"
description: "TikTok remote MCP server for Claude Code, Cursor & Codex: 15 endpoints from $0.002/call, set up with one command."
canonical: "https://feedmcp.com/mcp/tiktok/"
---
[MCP](../mcp.md) / [TikTok](../apis/tiktok.md)


# TikTok MCP Server: Let Claude, Cursor & AI Agents Read TikTok Data

Connect the **TikTok MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude Code, Cursor, Codex or Windsurf in one command and query **15 TikTok public data endpoints** in plain language. From **$0.002/call**, failed calls free, no TikTok login or cookies needed.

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

## 2. All 15 TikTok endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [TikTok video search](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `tiktok.videos.search` | Search videos by keyword, by relevance or most liked, within a time range and region | $0.002 |
| [TikTok video](https://feedmcp.com/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `tiktok.videos.get` | One video: caption, hashtags, cover, duration, author, and its views, likes, comments, shares and saves | $0.002 |
| [TikTok video comments](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `tiktok.videos.comments.list` | Comments under a video: text, time, commenter, likes and reply count, page by page | $0.002 |
| [TikTok profile](https://feedmcp.com/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `tiktok.users.get` | An account: name, username, bio, avatar, verification, followers, following, videos and likes received | $0.002 |
| [TikTok account videos](https://feedmcp.com/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `tiktok.users.videos.list` | An account's videos, newest first, page by page | $0.002 |
| [TikTok trending searches](https://feedmcp.com/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `tiktok.trends.list` | Today's trending search terms on TikTok | $0.002 |
| [TikTok ad search](https://feedmcp.com/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `tiktok.ads.search` | Search TikTok's public Ads Library (ads shown in Europe) by keyword or advertiser: advertiser, copy, video, first and last shown, reach range, 12 a page | $0.004 |
| [TikTok ad](https://feedmcp.com/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `tiktok.ads.get` | One ad in the TikTok Ads Library: advertiser, video, cover, countries, first and last shown and reach range | $0.004 |
| [TikTok Shop product search](https://feedmcp.com/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `tiktok.shop.products.search` | Search TikTok Shop products by keyword: title, price, rating, review count, units sold, shop and image, by country, page by page | $0.004 |
| [TikTok Shop product](https://feedmcp.com/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `tiktok.shop.products.get` | One TikTok Shop product: title, images, price, list price, units sold, rating, reviews, category, and the shop's rating, followers and total sales | $0.004 |
| [TikTok Shop product reviews](https://feedmcp.com/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `tiktok.shop.products.reviews.list` | A product's buyer reviews: text, stars, time, variant bought, images and verified purchase, about 10 a page, page by page | $0.004 |
| [TikTok Shop seller products](https://feedmcp.com/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `tiktok.shop.sellers.products.list` | A shop's products: title, price, rating, reviews, units sold and image, by best sellers or newest, 20 a page | $0.004 |
| [TikTok comment replies](https://feedmcp.com/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `tiktok.videos.comments.replies.list` | Replies under one TikTok comment: text, time, author and likes, page by page | $0.002 |
| [TikTok account search](https://feedmcp.com/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `tiktok.users.search` | Find TikTok accounts by keyword: username, name, bio, avatar, verification, followers, following, videos and likes, 20 a page | $0.002 |
| [TikTok transcript](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `tiktok.videos.transcript.get` | What is said in a TikTok video: full text and timed segments; TikTok captions first, AI transcription for videos up to two minutes otherwise | $0.006 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all TikTok endpoints and their prices" (free)
- "Call `tiktok.videos.search` and summarize the results in a Markdown table, capping max_price at $0.002"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the TikTok MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.002/call with failed calls free.

### Does the TikTok MCP server require my own TikTok login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the TikTok MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [TikTok HTTP API docs](https://feedmcp.com/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
