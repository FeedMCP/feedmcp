---
title: "Connect Coze China (now TRAE Lite) to Xiaohongshu, Douyin & WeChat Data with an MCP Plugin | FeedMCP"
description: "Coze China (coze.cn) was renamed TRAE Lite on December 11, 2026. Accounts with the Resource library can create a plugin from the FeedMCP MCP server and…"
canonical: "https://feedmcp.com/integrations/coze/"
---
[Integrations](../integrations.md) / Coze China (now TRAE Lite)


# Connect Coze China (now TRAE Lite) to Xiaohongshu, Douyin & WeChat Data with an MCP Plugin

Coze China (coze.cn) was renamed TRAE Lite on December 11, 2026. Accounts with the Resource library can create a plugin from the FeedMCP MCP server and use it in agents and workflows to read public data from Xiaohongshu, Douyin, WeChat and 42 more platforms. In TRAE Lite coding, store your key as an environment variable and let the AI call the FeedMCP REST API.

| Item | Value |
| --- | --- |
| Method | MCP plugin (Resource library), or env variable + REST API (TRAE Lite coding) |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| Coverage | 45 platforms · 311 endpoints |
| Billing | Pay per call (from $0.0005), failures free, $0.10 trial credit ($10 min top-up, Alipay supported) |

## Setup steps

### 1. Create a spend-capped API key

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) ($0.10 free trial credit, no card) and create a dedicated API key (`fmk_live_…`) for Coze China (now TRAE Lite) with a spend cap.

### 2. Configure FeedMCP in Coze China (now TRAE Lite)

**Option 1: MCP plugin (accounts with the Resource library)**

1. Go to **Resource library**, choose **+ Resource → Plugin**, and pick **MCP** as the plugin type (create from an MCP service).
2. Set the plugin URL to `https://api.feedmcp.com/mcp`.
3. Add a row under **Header list** with the name `Authorization` and the value `Bearer fmk_live_YOUR_KEY`.
4. Save. The plugin syncs FeedMCP's 4 tools (`find`, `describe`, `call`, `account`). Test-run them, then choose **Publish**.
5. Add the plugin to an agent, or add a plugin node to a workflow and select it.

**Option 2: TRAE Lite coding**

1. In the AI coding environment, choose **➕ → Integrations → Environment variables → New variable** (top right). Name it `FEEDMCP_API_KEY` (names can't start with `COZE_`) and paste your key as the value.
2. Send this to the AI so it reads the variable and calls FeedMCP in code:

> Read the key from the FEEDMCP_API_KEY environment variable and call the FeedMCP REST API as described in https://feedmcp.com/agents.md. Start with today's Douyin trending list (GET https://api.feedmcp.com/v1/douyin/trends/list with the header Authorization: Bearer followed by the key).

### 3. Verify the connection

In the plugin test run, try the free `find` tool with `query` set to "Douyin trending". It should return `douyin.trends.list` at $0.003. `account` is free too. Test `call` once with `douyin.trends.list` for $0.003.

## Mainland China network & connectivity notes

- **No local scraper or proxy pool**: `https://api.feedmcp.com/mcp` and `https://api.feedmcp.com/v1/*` run on Cloudflare's global edge over standard HTTPS (port 443, stateless Streamable HTTP). All social platform requests run server-side—no local browser, platform account or residential proxies required.
- **Verify connectivity in 1 second (free, no key)**:

```bash
curl -i https://api.feedmcp.com/v1/catalog/status
```

- **Troubleshooting timeouts or TLS resets from mainland China networks**: If your local ISP or corporate firewall throttles Cloudflare edge routes, enable your system/HTTPS proxy inside desktop clients (Cherry Studio, WorkBuddy, Doubao Work) or set `HTTPS_PROXY` in server/workflow runners (DeepSeek API, Dify, n8n, Qwen-Agent), use a **30-second** request timeout, and send the same `Idempotency-Key` on retries.
- **Alipay & zero-risk trial**: Sign up with email for **$0.10 free trial credit** (no card, up to 33 calls), self-serve top-ups start at **$10 with Alipay supported**, balances never expire, and timeouts or failures cost **$0.00**.

## First prompts to try

| Prompt | Estimated cost |
| --- | --- |
| Use FeedMCP to get today's Douyin trending list and pick 3 short-video topics | 1 call, $0.003 |
| Use FeedMCP to read this WeChat article and summarize it (paste its URL) | 1 call, $0.03 |
| Workflow: every day at 9 AM, pull the Weibo top 10 trends into a topic digest | $0.003/day |

## Tips & guardrails

- The plugin stores your own key. **Don't list it in the plugin store**, or other people's calls will spend your balance. Give the key a spend cap.
- Don't import the whole `openapi.json` as a Coze plugin: it has 311 endpoints, while the MCP plugin has only 4 tools. The model finds the endpoint with `find` and fetches data with `call`, so it picks the right one more often.

## Questions

### How much does FeedMCP cost in Coze China (now TRAE Lite)?

Pay per call with no subscription, starting at $0.0005 (most platforms $0.003/call; Xiaohongshu and WeChat $0.03/call). Failed calls are free; $0.10 free trial credit on sign-up.

### How do I prevent Coze China (now TRAE Lite) from overspending?

Set a total spend cap on the API key in the console, and use `X-Max-Price` / `max_price` to cap individual calls.

### Which platforms can Coze China (now TRAE Lite) read through FeedMCP?

All 45 platforms and 311 endpoints: TikTok, YouTube, Instagram, X, Threads, Telegram, Reddit, LinkedIn, Facebook, Pinterest, Meta Ad Library, Google Ads Transparency, Xiaohongshu (RedNote), Douyin, Kuaishou, WeChat Official Accounts, WeChat Channels, WeChat Search, Weibo, Zhihu, Bilibili, JD.com, Taobao, 1688, Pinduoduo, Xianyu (Goofish), Dewu (POIZON), Amazon, eBay, Etsy, Temu, Shopee, AliExpress, Walmart, Alibaba.com, Google Shopping, Shopify, Google Search, Google Trends, Similarweb, Ahrefs, Semrush, SEO Keywords & Backlinks, Web Page Checks and AI answers (GEO). See [all endpoints](https://feedmcp.com/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations).

### How should users in mainland China connect Coze China (now TRAE Lite) to FeedMCP?

FeedMCP (`https://api.feedmcp.com/mcp`) runs on Cloudflare's global edge over standard HTTPS (port 443). All platform fetching runs server-side—no local browser scraper, platform cookies or residential proxy pool is needed. Test connectivity first with the free `GET https://api.feedmcp.com/v1/catalog/status` endpoint; if a local carrier or corporate network drops Cloudflare connections, route the client through an HTTPS/system proxy with a 30s timeout and reuse `Idempotency-Key` on retries. Top-ups start at $10 with Alipay supported.

## Other AI client guides

- [Claude Code](https://feedmcp.com/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (Streamable HTTP)
- [Claude (Desktop / Web)](https://feedmcp.com/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP server (Streamable HTTP)
- [Cursor](https://feedmcp.com/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`~/.cursor/mcp.json`)
- [OpenAI Codex CLI](https://feedmcp.com/integrations/codex/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`~/.codex/config.toml`)
- [Windsurf](https://feedmcp.com/integrations/windsurf/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`mcp_config.json`)
- [Google Antigravity](https://feedmcp.com/integrations/antigravity/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`mcp_config.json` or `agy mcp add`)
- [Cherry Studio](https://feedmcp.com/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：GUI remote MCP (Streamable HTTP)
- [ChatGPT (connectors / Custom GPT Actions)](https://feedmcp.com/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP connector (OAuth sign-in), or Custom GPT Actions (`/openapi.json`)
- [DeepSeek](https://feedmcp.com/integrations/deepseek/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：MCP client (Cherry Studio / Cline) or Function Calling
- [WorkBuddy](https://feedmcp.com/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP (Streamable HTTP) or `agents.md` setup
- [Doubao Work](https://feedmcp.com/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Paste one message into Doubao Work, or add a custom connector (HTTP / OAuth)
- [Qwen (Tongyi / Model Studio)](https://feedmcp.com/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP (Streamable HTTP) or HTTP tool calling
- [Dify & n8n Workflows](https://feedmcp.com/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Dify plugin (Marketplace) / OpenAPI import / HTTP Request node / MCP node
- [Postman / Apifox](https://feedmcp.com/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Import OpenAPI 3.1 by URL (`/openapi.json`)
- [Chinese AI clients compatibility list](https://feedmcp.com/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Setup for Trae, CodeBuddy, QwenWork, Dify, Lingma and more

---

HTML version: https://feedmcp.com/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations
