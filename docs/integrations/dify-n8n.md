---
title: "Connect FeedMCP to Dify & n8n Workflows (Social Media Data MCP & API) | FeedMCP"
description: "Import https://feedmcp.com/openapi.json directly into Dify as a custom tool, or wire FeedMCP into n8n via HTTP Request or MCP Client nodes for scheduled…"
canonical: "https://feedmcp.com/integrations/dify-n8n/"
---
[Integrations](../integrations.md) / Dify & n8n Workflows


# Connect FeedMCP to Dify & n8n Workflows (Social Media Data MCP & API)

Import `https://feedmcp.com/openapi.json` directly into Dify as a custom tool, or wire FeedMCP into n8n via HTTP Request or MCP Client nodes for scheduled monitoring.

| Item | Value |
| --- | --- |
| Method | OpenAPI import / HTTP Request node / MCP node |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| Coverage | 21 platforms · 194 endpoints |
| Billing | Pay per call (from $0.0005), failures free, $0.10 trial credit ($10 min top-up, Alipay supported) |

## Setup steps

### 1. Create a spend-capped API key

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) ($0.10 free trial credit, no card) and create a dedicated API key (`fmk_live_…`) for Dify & n8n Workflows with a spend cap.

### 2. Configure FeedMCP in Dify & n8n Workflows

### Dify
1. Open **Tools → Custom → Create Custom Tool**.
2. Import Schema from URL: `https://feedmcp.com/openapi.json`.
3. Set Auth to **API Key → Bearer** with `fmk_live_YOUR_KEY`.

### n8n
In an **HTTP Request** node:

| Field | Value |
| --- | --- |
| Method | `GET` |
| URL | `https://api.feedmcp.com/v1/tiktok/trends/list` (swap any endpoint path) |
| Authentication | Generic Credential Type → Header Auth |
| Header Name / Value | `Authorization` / `Bearer fmk_live_YOUR_KEY` |
| Recommended headers | `X-Max-Price: 0.02` and `Idempotency-Key: {{$execution.id}}` |

### 3. Verify the connection

Run a test call in Dify or Execute Node in n8n and verify `code: "ok"` with `meta.billing`.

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
| Daily 9 AM sweep of competitor Meta + TikTok ads summarized to Slack | ~$0.012/day |
| Monitor 5 industry WeChat accounts and archive new articles into Notion/Airtable | Billed per new article |
| Weekly TikTok Shop buyer review digest emailed to your product team | ~$0.03/week |

## Tips & guardrails

Always pass an `Idempotency-Key` (e.g., execution ID + item ID) in scheduled workflows so automatic retries never double-charge.

## Questions

### How much does FeedMCP cost in Dify & n8n Workflows?

Pay per call with no subscription, starting at $0.0005 (most platforms $0.003/call; Xiaohongshu and WeChat $0.03/call). Failed calls are free; $0.10 free trial credit on sign-up.

### How do I prevent Dify & n8n Workflows from overspending?

Set a total spend cap on the API key in the console, and use `X-Max-Price` / `max_price` to cap individual calls.

### Which platforms can Dify & n8n Workflows read through FeedMCP?

All 21 platforms and 194 endpoints: TikTok, YouTube, Instagram, X, Threads, Telegram, Reddit, LinkedIn, Facebook, Pinterest, Meta Ad Library, Google Ads Transparency, Xiaohongshu (RedNote), Douyin, Kuaishou, WeChat Official Accounts, WeChat Channels, WeChat Search, Weibo, Zhihu and Bilibili. See [all endpoints](https://feedmcp.com/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations).

### How should users in mainland China connect Dify & n8n Workflows to FeedMCP?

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
- [Doubao Work](https://feedmcp.com/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Desktop custom connector (HTTP / OAuth)
- [Coze China (now TRAE Lite)](https://feedmcp.com/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：MCP plugin (Resource library), or env variable + REST API (TRAE Lite coding)
- [Qwen (Tongyi / Model Studio)](https://feedmcp.com/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP (Streamable HTTP) or HTTP tool calling
- [Postman / Apifox](https://feedmcp.com/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Import OpenAPI 3.1 by URL (`/openapi.json`)
- [Chinese AI clients compatibility list](https://feedmcp.com/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Setup for Trae, CodeBuddy, QwenWork, Dify, Lingma and more

---

HTML version: https://feedmcp.com/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations
