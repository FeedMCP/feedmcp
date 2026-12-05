---
title: "MCP server: let Claude and Cursor read TikTok, YouTube, Instagram, X and Xiaohongshu | FeedMCP"
description: "Social media data MCP: one line to add it to Claude Code, Cursor, Codex or Cherry Studio, then read TikTok, YouTube, Instagram, X, Threads, Telegram, Reddit, LinkedIn, Facebook, Pinterest, Meta Ad Library, Google Ads Transparency, Xiaohongshu (RedNote), Douyin, Kuaishou, WeChat Official Accounts, WeChat Channels, WeChat Search, Weibo, Zhihu and Bilibili."
canonical: "https://feedmcp.com/mcp/"
---
# FeedMCP MCP server: let your AI read TikTok, YouTube, Instagram, X and Xiaohongshu

[![FeedMCP MCP connector](https://glama.ai/mcp/connectors/com.feedmcp/mcp/badges/score.svg)](https://glama.ai/mcp/connectors/com.feedmcp/mcp)

Install FeedMCP in Claude, Cursor or Codex, then ask for the data you need; the AI finds the endpoint, checks the price and calls it. 193 endpoints on 21 platforms, billed per call, failures free.

| Item | Value |
| --- | --- |
| URL | `https://api.feedmcp.com/mcp` |
| Transport | Streamable HTTP |
| Auth | OAuth 2.1 sign-in (no key), or `Authorization: Bearer fmk_live_…` |
| Tools | `find` · `describe` · `call` · `account` |

## Step 1: choose how to sign in

- **OAuth (no key)**: ChatGPT and Claude connectors and other clients with OAuth support only need the URL; sign in to FeedMCP in the browser when connecting and click Allow. New emails get an account with $0.10 of trial credit, no card.
- **API key**: Claude Code, Cursor, Codex, Cherry Studio and scripts can use a key. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) and give your AI its own key with a spend cap.

## Step 2: add it to your AI

Quick configs below; for **ChatGPT, DeepSeek, WorkBuddy, Windsurf, Qwen, Dify or n8n**, see all [12 AI client integration guides](https://feedmcp.com/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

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

URL `https://api.feedmcp.com/mcp`, Streamable HTTP transport. Clients with OAuth support sign in directly; otherwise send the header `Authorization: Bearer fmk_live_…`.

## Step 3: just ask

- "What are people asking under this TikTok video?" (paste the link)
- "Find this month's YouTube videos about camping gear and sort them by views."
- "What is trending on X in the UK right now?"
- "Summarize the comments under this Instagram reel."
- "What are people asking under this Xiaohongshu note?"

## The four tools

| Tool | What it does | Cost |
| --- | --- | --- |
| `find` | Find endpoints for what you want, with IDs and prices | Free |
| `describe` | Parameters, fields and price of one endpoint | Free |
| `call` | Call an endpoint; charged only on success | Listed price |
| `account` | Balance and what this key or OAuth authorization has spent | Free |

Full details in the [MCP reference](https://feedmcp.com/docs/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

## MCP servers by platform (21 platforms)

| Platform MCP guide | Endpoints | From |
| --- | --- | --- |
| [TikTok MCP](https://feedmcp.com/mcp/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 15 | $0.002 |
| [YouTube MCP](https://feedmcp.com/mcp/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | $0.002 |
| [Instagram MCP](https://feedmcp.com/mcp/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 9 | $0.002 |
| [X (Twitter) MCP](https://feedmcp.com/mcp/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 21 | $0.0003 |
| [Threads MCP](https://feedmcp.com/mcp/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 5 | $0.003 |
| [Telegram MCP](https://feedmcp.com/mcp/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.002 |
| [Reddit MCP](https://feedmcp.com/mcp/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 6 | $0.004 |
| [LinkedIn MCP](https://feedmcp.com/mcp/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | $0.004 |
| [Facebook MCP](https://feedmcp.com/mcp/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 4 | $0.004 |
| [Pinterest MCP](https://feedmcp.com/mcp/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.004 |
| [Meta Ad Library MCP](https://feedmcp.com/mcp/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 5 | $0.004 |
| [Google Ads Transparency MCP](https://feedmcp.com/mcp/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.004 |
| [Xiaohongshu (RedNote) MCP](https://feedmcp.com/mcp/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 22 | $0.02 |
| [Douyin MCP](https://feedmcp.com/mcp/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 29 | $0.002 |
| [Kuaishou MCP](https://feedmcp.com/mcp/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | $0.002 |
| [WeChat Official Accounts MCP](https://feedmcp.com/mcp/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | $0.02 |
| [WeChat Channels MCP](https://feedmcp.com/mcp/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 7 | $0.015 |
| [WeChat Search MCP](https://feedmcp.com/mcp/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 3 | $0.02 |
| [Weibo MCP](https://feedmcp.com/mcp/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | $0.002 |
| [Zhihu MCP](https://feedmcp.com/mcp/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 10 | $0.002 |
| [Bilibili MCP](https://feedmcp.com/mcp/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | 8 | $0.002 |

## Questions

### Does it work without a key?

Yes. Clients with OAuth support (ChatGPT and Claude connectors and others) open the browser so you can sign in to FeedMCP and authorize; no key to copy. Both ways bill the same balance per call, and find and describe are free.

### Can the AI overspend?

Give the AI its own key with a spend cap; it stops at the cap. It can also check prices with describe and set max_price per call.

### Does it work in ChatGPT?

Yes. Add a connector in ChatGPT with the URL `https://api.feedmcp.com/mcp`, choose OAuth, sign in to FeedMCP and click Allow.

---

HTML version: https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site
