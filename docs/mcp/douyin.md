---
title: "Douyin MCP Server: 31 Endpoints for AI Agents | FeedMCP"
description: "Douyin remote MCP server for Claude Code, Cursor & Codex: 31 endpoints from $0.003/call, set up with one command."
canonical: "https://feedmcp.com/mcp/douyin/"
---
[MCP](../mcp.md) / [Douyin](../apis/douyin.md)


# Douyin MCP Server: Let Claude, Cursor & AI Agents Read Douyin Data

Connect the **Douyin MCP server** (via FeedMCP's hosted Streamable HTTP endpoint `https://api.feedmcp.com/mcp`) to Claude, ChatGPT, Claude Code, Cursor, Codex or Windsurf in one command and query **31 Douyin public data endpoints** in plain language. OAuth 2.1 or API key, 4 compact tools (no context bloat), from **$0.003/call**, failed calls free, no Douyin login or cookies needed.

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

## 2. All 31 Douyin endpoints available via MCP

| Endpoint | ID | What it returns | Price |
| --- | --- | --- | --- |
| [Douyin video](https://feedmcp.com/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.videos.get` | One video: caption, hashtags, cover, length, author, and its plays, likes, comments, shares and saves | $0.003 |
| [Douyin video comments](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.videos.comments.list` | Comments under a video: text, time, commenter, likes and reply count, page by page | $0.003 |
| [Douyin account](https://feedmcp.com/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.users.get` | An account: name, handle, bio, avatar, verification, followers, following, videos and likes received | $0.003 |
| [Douyin account videos](https://feedmcp.com/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.users.videos.list` | An account's videos, newest first, page by page | $0.003 |
| [Douyin trending list](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.trends.list` | The Douyin trending list right now: rank, heat and label | $0.003 |
| [Douyin video search](https://feedmcp.com/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.videos.search` | Search videos by keyword, ordered by relevance, most liked or newest, within a time range | $0.03 |
| [Douyin comment replies](https://feedmcp.com/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.videos.comments.replies.list` | Replies under one Douyin comment: text, time, author and likes, page by page | $0.003 |
| [Douyin account search](https://feedmcp.com/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.users.search` | Find Douyin accounts by keyword: sec_user_id, name, avatar, followers, likes and videos, 30 a page | $0.003 |
| [Douyin account to Xingtu ID](https://feedmcp.com/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.xingtu.creators.lookup` | Look up a Douyin account's Xingtu creator ID by its sec_user_id or profile link; every Xingtu endpoint takes that ID | $0.003 |
| [Xingtu creator search](https://feedmcp.com/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.xingtu.creators.search` | Search Xingtu creators by name or content: followers, rates, expected views, interaction and completion rates, CPM and star index, 20 a page, with follower filters | $0.006 |
| [Xingtu creator profile](https://feedmcp.com/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.xingtu.creators.get` | A Xingtu creator: name, avatar, gender, location, followers, content tags and the linked Douyin account | $0.006 ($0.07 on automatic fallback) |
| [Xingtu creator rates](https://feedmcp.com/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.xingtu.creators.rates.get` | What a creator charges on Xingtu for each kind of work (integrated, custom, short drama, co-creation), with list price and settlement, in CNY | $0.06 |
| [Xingtu creator follower profile](https://feedmcp.com/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.xingtu.creators.followers.get` | Who follows a creator: gender, age, province, city, city tier, device, interests and Douyin's eight consumer groups, with counts and shares | $0.006 |
| [Xingtu creator viewer profile](https://feedmcp.com/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.xingtu.creators.audience.get` | Who watches a creator's videos: gender, age, region, city tier, device, interests and consumer groups | $0.006 |
| [Xingtu creator performance](https://feedmcp.com/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.xingtu.creators.metrics` | A creator's recent videos: median views, average likes, comments and shares, interaction and completion rates, average watch time, expected CPM and CPE | $0.006 ($0.15 on automatic fallback) |
| [Xingtu creator cost estimate](https://feedmcp.com/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.xingtu.creators.costs.get` | Xingtu's estimated views, CPM and CPE for a creator (21-60s and 60s+ videos, CNY) | $0.01 |
| [Xingtu creator content mix](https://feedmcp.com/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.xingtu.creators.content_mix.get` | What a creator's recent videos are about: count and share per content type | $0.006 |
| [Xingtu creator videos](https://feedmcp.com/apis/douyin/xingtu/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.xingtu.creators.videos.list` | A creator's videos with the views, likes, comments, completion and interaction rates Xingtu shows, 20 a page | $0.006 |
| [Xingtu similar creators](https://feedmcp.com/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.xingtu.creators.similar.list` | Creators Xingtu recommends as similar in content: followers, expected views, star index and CPM | $0.003 |
| [Xingtu video report](https://feedmcp.com/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.xingtu.videos.report.get` | Xingtu's figures for one Douyin video: views, likes, comments, shares, saves, completion and interaction rates and length | $0.006 |
| [Douyin keyword index](https://feedmcp.com/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.index.keywords.history` | Daily composite and search index of 1–5 keywords on Douyin, the last 30 days by default, optionally by province. Only keywords Douyin Index tracks have data; rare long-tail words have none | $0.01 |
| [Douyin related keywords](https://feedmcp.com/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.index.keywords.related` | The words most related to a keyword on Douyin for a week: rank, search index and change in relevance. Only keywords Douyin Index tracks have data; rare long-tail words have none | $0.003 |
| [Douyin keyword audience](https://feedmcp.com/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.index.keywords.audience.get` | Who searches and watches a keyword on Douyin: age, gender, province, city, city tier and interests, with share and TGI | $0.003 |
| [Douyin live topics](https://feedmcp.com/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.index.trends.list` | Ocean Engine’s live topic board or fastest-rising board, about 30 entries: topic, heat index and category | $0.003 |
| [Douyin high-index videos](https://feedmcp.com/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.index.videos.search` | High-index Douyin videos Ocean Engine puts forward for a keyword: caption, author, likes, index and length, optionally only low-follower hits or high completion, follow or like rates | $0.003 |
| [Douyin creator core figures](https://feedmcp.com/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.index.creators.metrics` | A creator’s average daily likes, new followers, shares and comments over 7 and 30 days, with the change on the previous period | $0.003 |
| [Douyin creator audience (Ocean Engine)](https://feedmcp.com/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.index.creators.audience.get` | A creator’s followers by gender, age, province, city, city tier, device brand, device price and interest, with share and TGI | $0.003 |
| [Douyin creator top videos](https://feedmcp.com/apis/douyin/index/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.index.creators.videos.list` | A creator’s top videos over up to 30 days, by likes, comments, shares, new followers, index or newest, 12 per ranking | $0.003 |
| [Douyin account daily figures](https://feedmcp.com/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.users.history` | A Douyin account’s new likes, videos, comments or shares for each recent day | $0.003 |
| [Douyin shop product](https://feedmcp.com/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.shop.products.get` | One Douyin shop product: title, price, list price, units sold, variant options, attributes, images, shipping, guarantees and shop | $0.025 |
| [Douyin shop product search](https://feedmcp.com/apis/douyin/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) | `douyin.shop.products.search` | Search Douyin shop products by keyword: title, price, image, shop and search position, plus sales in the last 30 days, positive-review rate and category when the platform gives them. First page only, about 10–30 products | $0.0124 |

## 3. Example prompts to try

- "Use FeedMCP `find` to list all Douyin endpoints and their prices" (free)
- "Call `douyin.videos.get` and summarize the results in a Markdown table, capping max_price at $0.003"
- "Check my remaining FeedMCP balance" (calls `account`, free)

## Questions

### How do I add the Douyin MCP server to Claude Code or Cursor?

Run `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"` in Claude Code, or add `https://api.feedmcp.com/mcp` to `~/.cursor/mcp.json`. ChatGPT and Claude connectors only need the URL and sign in with OAuth, no key. Endpoint discovery (`find`, `describe`) is free; data calls start at $0.003/call with failed calls free.

### Does the Douyin MCP server require my own Douyin login or cookies?

No. FeedMCP is a hosted remote Streamable HTTP MCP server that reads public data only—no personal account login, QR scan or browser cookies required.

### Which AI clients work with the Douyin MCP server?

Works with Claude Code, Claude Desktop, Cursor, Codex, Windsurf, Cherry Studio, WorkBuddy, DeepSeek, Dify, n8n, OpenClaw and Google Antigravity. See all [client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp).

Related: [Douyin HTTP API docs](https://feedmcp.com/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [MCP overview](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Full pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp) · [Answers](https://feedmcp.com/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp)

---

HTML version: https://feedmcp.com/mcp/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-mcp
