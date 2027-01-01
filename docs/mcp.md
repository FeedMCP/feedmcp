---
title: "Remote Social Media MCP Server (OAuth 2.1): Connect Claude, ChatGPT & Cursor to YouTube, X, Instagram, TikTok, LinkedIn & Reddit | FeedMCP"
description: "One hosted Streamable HTTP MCP server (https://api.feedmcp.com/mcp) for Claude, ChatGPT, Cursor and Codex across 45 platforms including YouTube, X (Twitter), Instagram, TikTok, LinkedIn, Reddit and Ad Libraries. OAuth 2.1 one-click sign-in (no API key), 4 compact tools, from $0.003/call (64% ≤ $0.006), $0.10 free trial, failed calls free."
canonical: "https://feedmcp.com/mcp/"
---
# FeedMCP MCP Server (OAuth 2.1, No API Key): Connect Claude, ChatGPT & Cursor to YouTube, X, Instagram, TikTok, LinkedIn, Reddit & 15 More Platforms

[![FeedMCP MCP connector](https://glama.ai/mcp/connectors/com.feedmcp/mcp/badges/score.svg)](https://glama.ai/mcp/connectors/com.feedmcp/mcp)

One hosted Streamable HTTP MCP server (https://api.feedmcp.com/mcp) for Claude, ChatGPT, Cursor and Codex across 45 platforms including YouTube, X (Twitter), Instagram, TikTok, LinkedIn, Reddit and Ad Libraries. OAuth 2.1 one-click sign-in (no API key), 4 compact tools, from $0.003/call (64% ≤ $0.006), $0.10 free trial, failed calls free.

Connect **Claude (web / desktop) or ChatGPT** with just `https://api.feedmcp.com/mcp` via **OAuth 2.1 one-click sign-in (no API key needed)**, or add the same hosted endpoint to **Claude Code, Cursor, Codex or Windsurf**—no local Docker containers, Playwright browsers or social media cookies. Instead of loading 100+ tool schemas into your context window, your AI discovers, prices and executes all 311 endpoints across **YouTube, X (Twitter), Instagram, TikTok, LinkedIn, Reddit, Meta/Google/LinkedIn/TikTok Ad Libraries**, plus Chinese platforms (Weibo, Zhihu, Bilibili, Xiaohongshu/RedNote, Douyin, WeChat) through 4 compact tools—pay per call from **$0.0005/item & $0.003/call** (64% ≤ $0.006/call), failures free.

| Item | Value |
| --- | --- |
| URL | `https://api.feedmcp.com/mcp` |
| Transport | Streamable HTTP |
| Auth | OAuth 2.1 one-click sign-in (PKCE S256 + dynamic client registration, no key), or `Authorization: Bearer fmk_live_…` |
| OAuth discovery (RFC 9728) | `https://api.feedmcp.com/.well-known/oauth-protected-resource/mcp` · `https://api.feedmcp.com/.well-known/oauth-authorization-server` |
| Tools | `find` · `describe` · `call` · `account` |
| Pricing | From $0.0005/item & **$0.003/call** (64% ≤ $0.006/call; Xiaohongshu/Douyin main search/WeChat $0.03–$0.04/call), $0.00 on failures — see [Pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) |

Step-by-step zero-key OAuth setup for Claude and ChatGPT: [Connect to Reddit, X, YouTube & LinkedIn](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-reddit-x-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) · [Connect to Xiaohongshu & Douyin](https://feedmcp.com/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

## Step 1: choose how to sign in

- **OAuth (no key)**: ChatGPT and Claude connectors and other clients with OAuth support only need the URL; sign in to FeedMCP in the browser when connecting and click Allow. New emails get an account with $0.10 of trial credit, no card.
- **API key**: Claude Code, Cursor, Codex, Cherry Studio and scripts can use a key. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) and give your AI its own key with a spend cap.

## Step 2: add it to your AI

Quick configs below; for **ChatGPT, Windsurf, n8n, Dify, DeepSeek and more**, see all [15 AI client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

### ChatGPT and Claude (web / desktop) connectors

Add a custom connector with the URL `https://api.feedmcp.com/mcp` and OAuth authentication (no key). Connecting opens the FeedMCP sign-in page in your browser: sign in with an email code, check which app is asking and click Allow. The authorization is listed on the [API keys page](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) of the console, where you can revoke it any time.

### Claude Code

```bash
claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer fmk_live_YOUR_KEY"
```

### Cursor

Add to `~/.cursor/mcp.json`:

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

### Codex

Add to `~/.codex/config.toml`:

```toml
[mcp_servers.feedmcp]
url = "https://api.feedmcp.com/mcp"
http_headers = { Authorization = "Bearer fmk_live_YOUR_KEY" }
```

### Cherry Studio

Settings → MCP servers → Add: type "Streamable HTTP", URL `https://api.feedmcp.com/mcp`, header `Authorization: Bearer fmk_live_…`.

### Any other MCP client

URL `https://api.feedmcp.com/mcp`, Streamable HTTP transport. Clients with OAuth support sign in directly; if yours connects but never offers a sign-in, use `https://api.feedmcp.com/mcp/login`. Otherwise send the header `Authorization: Bearer fmk_live_…`.

## Step 3: just ask

- "Search Reddit and X for recent threads comparing our product with competitors and summarize top complaints."
- "Pull the transcript and top comments under this YouTube or TikTok video and break down the opening hooks."
- "Check this company's latest public LinkedIn posts and active ads in the LinkedIn, Meta and Google Ad Libraries."
- "Summarize the comments and nested replies under this Instagram Reel."
- "Compare consumer sentiment across TikTok, Instagram and Xiaohongshu (RedNote) for portable espresso makers."

## The four tools

| Tool | What it does | Cost |
| --- | --- | --- |
| `find` | Find endpoints for what you want, with IDs and prices | Free |
| `describe` | Parameters, fields and price of one endpoint | Free |
| `call` | Call an endpoint; charged only on success | Listed price |
| `account` | Balance and what this key or OAuth authorization has spent | Free |

Full details in the [MCP reference](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

## MCP servers by platform (45 platforms)

| Platform MCP guide | Endpoints | From |
| --- | --- | --- |
| [TikTok MCP](https://feedmcp.com/mcp/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 19 | $0.003 |
| [YouTube MCP](https://feedmcp.com/mcp/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | $0.003 |
| [Instagram MCP](https://feedmcp.com/mcp/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 9 | $0.003 |
| [X (Twitter) MCP](https://feedmcp.com/mcp/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 21 | $0.0005 |
| [Threads MCP](https://feedmcp.com/mcp/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 5 | $0.006 |
| [Telegram MCP](https://feedmcp.com/mcp/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.003 |
| [Reddit MCP](https://feedmcp.com/mcp/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 6 | $0.006 |
| [LinkedIn MCP](https://feedmcp.com/mcp/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | $0.006 |
| [Facebook MCP](https://feedmcp.com/mcp/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 7 | $0.003 |
| [Pinterest MCP](https://feedmcp.com/mcp/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.006 |
| [Meta Ad Library MCP](https://feedmcp.com/mcp/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 5 | $0.006 |
| [Google Ads Transparency MCP](https://feedmcp.com/mcp/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.006 |
| [Xiaohongshu (RedNote) MCP](https://feedmcp.com/mcp/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 25 | $0.0086 |
| [Douyin MCP](https://feedmcp.com/mcp/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 31 | $0.003 |
| [Kuaishou MCP](https://feedmcp.com/mcp/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 9 | $0.003 |
| [WeChat Official Accounts MCP](https://feedmcp.com/mcp/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | $0.03 |
| [WeChat Channels MCP](https://feedmcp.com/mcp/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 7 | $0.025 |
| [WeChat Search MCP](https://feedmcp.com/mcp/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.03 |
| [Weibo MCP](https://feedmcp.com/mcp/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | $0.003 |
| [Zhihu MCP](https://feedmcp.com/mcp/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 10 | $0.003 |
| [Bilibili MCP](https://feedmcp.com/mcp/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | $0.003 |
| [JD.com MCP](https://feedmcp.com/mcp/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 6 | $0.0038 |
| [Taobao MCP](https://feedmcp.com/mcp/taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 2 | $0.007 |
| [1688 MCP](https://feedmcp.com/mcp/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 9 | $0.006 |
| [Pinduoduo MCP](https://feedmcp.com/mcp/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.0093 |
| [Xianyu (Goofish) MCP](https://feedmcp.com/mcp/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 4 | $0.003 |
| [Dewu (POIZON) MCP](https://feedmcp.com/mcp/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.003 |
| [Amazon MCP](https://feedmcp.com/mcp/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 9 | $0.003 |
| [eBay MCP](https://feedmcp.com/mcp/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.003 |
| [Etsy MCP](https://feedmcp.com/mcp/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.003 |
| [Temu MCP](https://feedmcp.com/mcp/temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 2 | $0.006 |
| [Shopee MCP](https://feedmcp.com/mcp/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.003 |
| [AliExpress MCP](https://feedmcp.com/mcp/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.006 |
| [Walmart MCP](https://feedmcp.com/mcp/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 4 | $0.003 |
| [Alibaba.com MCP](https://feedmcp.com/mcp/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 2 | $0.003 |
| [Google Shopping MCP](https://feedmcp.com/mcp/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 4 | $0.003 |
| [Shopify MCP](https://feedmcp.com/mcp/shopify/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 1 | $0.003 |
| [Google Search MCP](https://feedmcp.com/mcp/google_search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.003 |
| [Google Trends MCP](https://feedmcp.com/mcp/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 6 | $0.003 |
| [Similarweb MCP](https://feedmcp.com/mcp/similarweb/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.003 |
| [Ahrefs MCP](https://feedmcp.com/mcp/ahrefs/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 4 | $0.0086 |
| [Semrush MCP](https://feedmcp.com/mcp/semrush/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 2 | $0.0124 |
| [SEO Keywords & Backlinks MCP](https://feedmcp.com/mcp/seo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 10 | $0.0465 |
| [Web Page Checks MCP](https://feedmcp.com/mcp/web/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 2 | $0.003 |
| [AI answers (GEO) MCP](https://feedmcp.com/mcp/ai_answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 14 | $0.003 |

## Questions

### Does it work without a key?

Yes. Clients with OAuth support (ChatGPT and Claude connectors and others) open the browser so you can sign in to FeedMCP and authorize; no key to copy. Both ways bill the same balance per call, and find and describe are free.

### Can the AI overspend?

Give the AI its own key with a spend cap; it stops at the cap. It can also check prices with describe and set max_price per call.

### Does it work in ChatGPT?

Yes. Add a connector in ChatGPT with the URL `https://api.feedmcp.com/mcp`, choose OAuth, sign in to FeedMCP and click Allow.

---

HTML version: https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site
