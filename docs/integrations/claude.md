---
title: "Connect Claude Desktop & Claude.ai to Reddit, X, YouTube, TikTok, IG & LinkedIn MCP (OAuth 2.1) | FeedMCP"
description: "Connect FeedMCP to Claude Desktop or Claude.ai via OAuth 2.1 (no API key) so Claude can search live public posts, comments, transcripts and ads across…"
canonical: "https://feedmcp.com/integrations/claude/"
---
[Integrations](../integrations.md) / Claude (Desktop / Web)


# Connect Claude Desktop & Claude.ai to Reddit, X, YouTube, TikTok, IG & LinkedIn MCP (OAuth 2.1)

Connect FeedMCP to Claude Desktop or Claude.ai via OAuth 2.1 (no API key) so Claude can search live public posts, comments, transcripts and ads across Reddit, X, YouTube, TikTok, Instagram, LinkedIn and more.

| Item | Value |
| --- | --- |
| Method | Remote MCP server (Streamable HTTP) |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| Coverage | 45 platforms · 311 endpoints |
| Billing | Pay per call (from $0.0005), failures free, $0.10 trial credit ($10 min top-up, Alipay supported) |

## Setup steps

### 1. Create a spend-capped API key

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) ($0.10 free trial credit, no card) and create a dedicated API key (`fmk_live_…`) for Claude (Desktop / Web) with a spend cap.

### 2. Configure FeedMCP in Claude (Desktop / Web)

**Option 1: custom connector (recommended, no key)**: Claude web or desktop → **Settings → Connectors → Add custom connector**, enter `https://api.feedmcp.com/mcp`, click Connect, then sign in to FeedMCP in the browser and click Allow.

**Option 2: config file + API key**: in Claude Desktop (`~/Library/Application Support/Claude/claude_desktop_config.json` on macOS), bridge with `mcp-remote` (drop the two `--header` items and `mcp-remote` signs in with OAuth instead):

```json
{
  "mcpServers": {
    "feedmcp": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://api.feedmcp.com/mcp",
        "--header",
        "Authorization: Bearer fmk_live_YOUR_KEY"
      ]
    }
  }
}
```

### 3. Verify the connection

Restart Claude Desktop and check the tool menu to confirm `find`, `describe`, `call` and `account` appear.

## First prompts to try

| Prompt | Estimated cost |
| --- | --- |
| Read this X Article and summarize the 5 main arguments | 1 call, $0.003 |
| Check Nike's active ads in the Meta Ad Library and summarize the top 10 copy hooks | 1 call, $0.006 |
| Check my remaining FeedMCP balance and key spend cap | Calls account (free) |

## Tips & guardrails

Never paste your live API key into chat messages; keep it strictly inside your local MCP configuration.

## Questions

### How much does FeedMCP cost in Claude (Desktop / Web)?

Pay per call with no subscription, starting at $0.0005 (most platforms $0.003/call; Xiaohongshu and WeChat $0.03/call). Failed calls are free; $0.10 free trial credit on sign-up.

### How do I prevent Claude (Desktop / Web) from overspending?

Set a total spend cap on the API key in the console, and use `X-Max-Price` / `max_price` to cap individual calls.

### Which platforms can Claude (Desktop / Web) read through FeedMCP?

All 45 platforms and 311 endpoints: TikTok, YouTube, Instagram, X, Threads, Telegram, Reddit, LinkedIn, Facebook, Pinterest, Meta Ad Library, Google Ads Transparency, Xiaohongshu (RedNote), Douyin, Kuaishou, WeChat Official Accounts, WeChat Channels, WeChat Search, Weibo, Zhihu, Bilibili, JD.com, Taobao, 1688, Pinduoduo, Xianyu (Goofish), Dewu (POIZON), Amazon, eBay, Etsy, Temu, Shopee, AliExpress, Walmart, Alibaba.com, Google Shopping, Shopify, Google Search, Google Trends, Similarweb, Ahrefs, Semrush, SEO Keywords & Backlinks, Web Page Checks and AI answers (GEO). See [all endpoints](https://feedmcp.com/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations).

## Other AI client guides

- [Claude Code](https://feedmcp.com/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (Streamable HTTP)
- [Cursor](https://feedmcp.com/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`~/.cursor/mcp.json`)
- [OpenAI Codex CLI](https://feedmcp.com/integrations/codex/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`~/.codex/config.toml`)
- [Windsurf](https://feedmcp.com/integrations/windsurf/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`mcp_config.json`)
- [Google Antigravity](https://feedmcp.com/integrations/antigravity/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`mcp_config.json` or `agy mcp add`)
- [Cherry Studio](https://feedmcp.com/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：GUI remote MCP (Streamable HTTP)
- [ChatGPT (connectors / Custom GPT Actions)](https://feedmcp.com/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP connector (OAuth sign-in), or Custom GPT Actions (`/openapi.json`)
- [DeepSeek](https://feedmcp.com/integrations/deepseek/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：MCP client (Cherry Studio / Cline) or Function Calling
- [WorkBuddy](https://feedmcp.com/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP (Streamable HTTP) or `agents.md` setup
- [Doubao Work](https://feedmcp.com/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Paste one message into Doubao Work, or add a custom connector (HTTP / OAuth)
- [Coze China (now TRAE Lite)](https://feedmcp.com/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：MCP plugin (Resource library), or env variable + REST API (TRAE Lite coding)
- [Qwen (Tongyi / Model Studio)](https://feedmcp.com/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP (Streamable HTTP) or HTTP tool calling
- [Dify & n8n Workflows](https://feedmcp.com/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Dify plugin (Marketplace) / OpenAPI import / HTTP Request node / MCP node
- [Postman / Apifox](https://feedmcp.com/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Import OpenAPI 3.1 by URL (`/openapi.json`)
- [Chinese AI clients compatibility list](https://feedmcp.com/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Setup for Trae, CodeBuddy, QwenWork, Dify, Lingma and more

---

HTML version: https://feedmcp.com/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations
