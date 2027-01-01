---
title: "Connect FeedMCP to Doubao Work (Social Media Data MCP & API) | FeedMCP"
description: "Copy one message from the quickstart into the Doubao Work desktop app to query public social media data in a work task, or add FeedMCP as a custom…"
canonical: "https://feedmcp.com/integrations/doubao/"
---
[Integrations](../integrations.md) / Doubao Work


# Connect FeedMCP to Doubao Work (Social Media Data MCP & API)

Copy one message from the quickstart into the Doubao Work desktop app to query public social media data in a work task, or add FeedMCP as a custom connector and sign in.

| Item | Value |
| --- | --- |
| Method | Paste one message into Doubao Work, or add a custom connector (HTTP / OAuth) |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| Coverage | 45 platforms · 311 endpoints |
| Billing | Pay per call (from $0.0005), failures free, $0.10 trial credit ($10 min top-up, Alipay supported) |

## Setup steps

### 1. Copy the setup message

Open the [quickstart](https://feedmcp.com/console/quickstart/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations), sign in with your email ($0.10 free trial credit, no card) and choose **Create key and copy**. The copied message already contains your key.

### 2. Send it to Doubao Work

In the Doubao Work desktop app, start a Local Computer task, paste the message and send it. It checks the key for free; once the reply shows your balance, you are set up. Paste the same message again when you start a new task.

### 3. Ask for data

For example, send "Use FeedMCP to get today's top 10 Douyin trends" ($0.003).

## Alternative: add a custom connector

Use this if Doubao Work says it cannot send the request, or if you would rather not use a key. You sign in through your browser.

1. Open Doubao Work on desktop. In Plugins or Connectors, choose **Add → New custom connector**.
2. Name it `FeedMCP`, choose `HTTP`, and enter `https://api.feedmcp.com/mcp` as the server URL. Leave custom headers blank and save.
3. Choose **Authorize**, sign in to FeedMCP and approve access in your browser, then enable the connector in Doubao Work.

Start a work task in Local Computer mode, enable FeedMCP and use free tool discovery to look up Douyin trends. Check that it returns the endpoint and price.

## First prompts to try

| Prompt | Estimated cost |
| --- | --- |
| Use FeedMCP to get today’s Douyin trends and suggest three content topics | 1 call, $0.003 |
| Use FeedMCP to read this WeChat article and summarize the main points (paste its URL) | 1 call, $0.03 |

## Tips & guardrails

Both ways run in a Local Computer task in the Doubao Work desktop app, not in the regular Doubao chat. The copied message contains your key, so do not forward it; you can cap its spend in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations). See the [Doubao Work help center](https://www.doubao.com/work/docs/zh-cn/articles/705018132598-plugins) for connector management.

## Questions

### How much does FeedMCP cost in Doubao Work?

Pay per call with no subscription, starting at $0.0005 (most platforms $0.003/call; Xiaohongshu and WeChat $0.03/call). Failed calls are free; $0.10 free trial credit on sign-up.

### How do I prevent Doubao Work from overspending?

Set a total spend cap on the API key in the console, and use `X-Max-Price` / `max_price` to cap individual calls.

### Which platforms can Doubao Work read through FeedMCP?

All 45 platforms and 311 endpoints: TikTok, YouTube, Instagram, X, Threads, Telegram, Reddit, LinkedIn, Facebook, Pinterest, Meta Ad Library, Google Ads Transparency, Xiaohongshu (RedNote), Douyin, Kuaishou, WeChat Official Accounts, WeChat Channels, WeChat Search, Weibo, Zhihu, Bilibili, JD.com, Taobao, 1688, Pinduoduo, Xianyu (Goofish), Dewu (POIZON), Amazon, eBay, Etsy, Temu, Shopee, AliExpress, Walmart, Alibaba.com, Google Shopping, Shopify, Google Search, Google Trends, Similarweb, Ahrefs, Semrush, SEO Keywords & Backlinks, Web Page Checks and AI answers (GEO). See [all endpoints](https://feedmcp.com/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations).

### How should users in mainland China connect Doubao Work to FeedMCP?

FeedMCP (`https://api.feedmcp.com/mcp`) runs on Cloudflare's global edge over standard HTTPS (port 443). All platform fetching runs server-side—no local browser scraper, platform cookies or residential proxy pool is needed. Test connectivity first with the free `GET https://api.feedmcp.com/v1/catalog/status` endpoint; if a local carrier or corporate network drops Cloudflare connections, route the client through an HTTPS/system proxy with a 30s timeout and reuse `Idempotency-Key` on retries. Top-ups start at $10 with Alipay supported.

## Mainland China network & connectivity notes

- **No local scraper or proxy pool**: `https://api.feedmcp.com/mcp` and `https://api.feedmcp.com/v1/*` run on Cloudflare's global edge over standard HTTPS (port 443, stateless Streamable HTTP). All social platform requests run server-side—no local browser, platform account or residential proxies required.
- **Verify connectivity in 1 second (free, no key)**:

```bash
curl -i https://api.feedmcp.com/v1/catalog/status
```

- **Troubleshooting timeouts or TLS resets from mainland China networks**: If your local ISP or corporate firewall throttles Cloudflare edge routes, enable your system/HTTPS proxy inside desktop clients (Cherry Studio, WorkBuddy, Doubao Work) or set `HTTPS_PROXY` in server/workflow runners (DeepSeek API, Dify, n8n, Qwen-Agent), use a **30-second** request timeout, and send the same `Idempotency-Key` on retries.
- **Alipay & zero-risk trial**: Sign up with email for **$0.10 free trial credit** (no card, up to 33 calls), self-serve top-ups start at **$10 with Alipay supported**, balances never expire, and timeouts or failures cost **$0.00**.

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
- [Coze China (now TRAE Lite)](https://feedmcp.com/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：MCP plugin (Resource library), or env variable + REST API (TRAE Lite coding)
- [Qwen (Tongyi / Model Studio)](https://feedmcp.com/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP (Streamable HTTP) or HTTP tool calling
- [Dify & n8n Workflows](https://feedmcp.com/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Dify plugin (Marketplace) / OpenAPI import / HTTP Request node / MCP node
- [Postman / Apifox](https://feedmcp.com/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Import OpenAPI 3.1 by URL (`/openapi.json`)
- [Chinese AI clients compatibility list](https://feedmcp.com/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Setup for Trae, CodeBuddy, QwenWork, Dify, Lingma and more

---

HTML version: https://feedmcp.com/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations
