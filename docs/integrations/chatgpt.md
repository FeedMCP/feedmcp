---
title: "Connect ChatGPT to Live Reddit, X, YouTube, TikTok, Instagram & LinkedIn via OAuth MCP | FeedMCP"
description: "Connect FeedMCP to ChatGPT via a remote OAuth 2.1 MCP connector (https://api.feedmcp.com/mcp — sign in and click Allow, no API key), or via Custom GPT…"
canonical: "https://feedmcp.com/integrations/chatgpt/"
---
[Integrations](../integrations.md) / ChatGPT (connectors / Custom GPT Actions)


# Connect ChatGPT to Live Reddit, X, YouTube, TikTok, Instagram & LinkedIn via OAuth MCP

Connect FeedMCP to ChatGPT via a **remote OAuth 2.1 MCP connector (`https://api.feedmcp.com/mcp` — sign in and click Allow, no API key)**, or via Custom GPT Actions (`/openapi.json`), to search live Reddit, X, YouTube, TikTok, Instagram, LinkedIn and Ad Libraries.

| Item | Value |
| --- | --- |
| Method | Remote MCP connector (OAuth sign-in), or Custom GPT Actions (`/openapi.json`) |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| Coverage | 45 platforms · 311 endpoints |
| Billing | Pay per call (from $0.0005), failures free, $0.10 trial credit ($10 min top-up, Alipay supported) |

## Setup steps

### 1. Create a spend-capped API key

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) ($0.10 free trial credit, no card) and create a dedicated API key (`fmk_live_…`) for ChatGPT (connectors / Custom GPT Actions) with a spend cap.

### 2. Configure FeedMCP in ChatGPT (connectors / Custom GPT Actions)

**Option 1: MCP connector (recommended, no key)**

1. ChatGPT → **Settings → Apps & Connectors → Create** (developer mode on).
2. Enter `https://api.feedmcp.com/mcp`, choose **OAuth** authentication and save.
3. ChatGPT opens the FeedMCP sign-in page: sign in with an email code (new emails get an account with trial credit), check that ChatGPT is the app asking and click Allow.

**Option 2: Custom GPT Actions**

1. Open ChatGPT → **Explore GPTs → Create → Configure → Actions → Create new action**.
2. Set Authentication to **API Key → Bearer** and paste your `fmk_live_…` key.
3. Import `https://feedmcp.com/openapi.json` (note: Custom GPTs cap actions at 30 operations per GPT, so trim `paths` to the 10–25 endpoints you use most).
4. Set Privacy policy URL to `https://feedmcp.com/privacy/` and save.

### 3. Verify the connection

Test a $0.003 endpoint (such as `tiktok.trends.list` or `douyin.trends.list`) in the GPT preview pane and confirm `code: "ok"`.

## First prompts to try

| Prompt | Estimated cost |
| --- | --- |
| Fetch this Xiaohongshu note and summarize the top 5 questions in its comments | 2 calls, $0.04 |
| Pull today's top 10 TikTok trends and suggest 3 video hooks | 1 call, $0.003 |
| Fetch the transcript and top 20 comments for this YouTube video | 2 calls, $0.009 |

## Tips & guardrails

The MCP connector signs in with OAuth; the authorization appears as "OAuth" on the [API keys page](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) and can be revoked any time. Custom GPT Actions use a Bearer key: give it its own key with a spend cap.

## Questions

### How much does FeedMCP cost in ChatGPT (connectors / Custom GPT Actions)?

Pay per call with no subscription, starting at $0.0005 (most platforms $0.003/call; Xiaohongshu and WeChat $0.03/call). Failed calls are free; $0.10 free trial credit on sign-up.

### How do I prevent ChatGPT (connectors / Custom GPT Actions) from overspending?

Set a total spend cap on the API key in the console, and use `X-Max-Price` / `max_price` to cap individual calls.

### Which platforms can ChatGPT (connectors / Custom GPT Actions) read through FeedMCP?

All 45 platforms and 311 endpoints: TikTok, YouTube, Instagram, X, Threads, Telegram, Reddit, LinkedIn, Facebook, Pinterest, Meta Ad Library, Google Ads Transparency, Xiaohongshu (RedNote), Douyin, Kuaishou, WeChat Official Accounts, WeChat Channels, WeChat Search, Weibo, Zhihu, Bilibili, JD.com, Taobao, 1688, Pinduoduo, Xianyu (Goofish), Dewu (POIZON), Amazon, eBay, Etsy, Temu, Shopee, AliExpress, Walmart, Alibaba.com, Google Shopping, Shopify, Google Search, Google Trends, Similarweb, Ahrefs, Semrush, SEO Keywords & Backlinks, Web Page Checks and AI answers (GEO). See [all endpoints](https://feedmcp.com/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations).

## Other AI client guides

- [Claude Code](https://feedmcp.com/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (Streamable HTTP)
- [Claude (Desktop / Web)](https://feedmcp.com/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP server (Streamable HTTP)
- [Cursor](https://feedmcp.com/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`~/.cursor/mcp.json`)
- [OpenAI Codex CLI](https://feedmcp.com/integrations/codex/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`~/.codex/config.toml`)
- [Windsurf](https://feedmcp.com/integrations/windsurf/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`mcp_config.json`)
- [Google Antigravity](https://feedmcp.com/integrations/antigravity/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`mcp_config.json` or `agy mcp add`)
- [Cherry Studio](https://feedmcp.com/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：GUI remote MCP (Streamable HTTP)
- [DeepSeek](https://feedmcp.com/integrations/deepseek/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：MCP client (Cherry Studio / Cline) or Function Calling
- [WorkBuddy](https://feedmcp.com/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP (Streamable HTTP) or `agents.md` setup
- [Doubao Work](https://feedmcp.com/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Paste one message into Doubao Work, or add a custom connector (HTTP / OAuth)
- [Coze China (now TRAE Lite)](https://feedmcp.com/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：MCP plugin (Resource library), or env variable + REST API (TRAE Lite coding)
- [Qwen (Tongyi / Model Studio)](https://feedmcp.com/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP (Streamable HTTP) or HTTP tool calling
- [Dify & n8n Workflows](https://feedmcp.com/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Dify plugin (Marketplace) / OpenAPI import / HTTP Request node / MCP node
- [Postman / Apifox](https://feedmcp.com/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Import OpenAPI 3.1 by URL (`/openapi.json`)
- [Chinese AI clients compatibility list](https://feedmcp.com/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Setup for Trae, CodeBuddy, QwenWork, Dify, Lingma and more

---

HTML version: https://feedmcp.com/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations
