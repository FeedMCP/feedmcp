---
title: "Import the FeedMCP OpenAPI Spec into Postman or Apifox to Test Social Media Data APIs | FeedMCP"
description: "All 311 FeedMCP data endpoints are described in one public OpenAPI 3.1 file (https://feedmcp.com/openapi.json). Import it by URL into Postman or Apifox to…"
canonical: "https://feedmcp.com/integrations/postman-apifox/"
---
[Integrations](../integrations.md) / Postman / Apifox


# Import the FeedMCP OpenAPI Spec into Postman or Apifox to Test Social Media Data APIs

All 311 FeedMCP data endpoints are described in one public OpenAPI 3.1 file (`https://feedmcp.com/openapi.json`). Import it by URL into Postman or Apifox to see every endpoint's parameters and response fields, set a Bearer key once, test TikTok, YouTube, Instagram, X, Reddit and Xiaohongshu calls, then generate Python, Node.js or curl code.

| Item | Value |
| --- | --- |
| Method | Import OpenAPI 3.1 by URL (`/openapi.json`) |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| Coverage | 45 platforms · 311 endpoints |
| Billing | Pay per call (from $0.0005), failures free, $0.10 trial credit ($10 min top-up, Alipay supported) |

## Setup steps

### 1. Create a spend-capped API key

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) ($0.10 free trial credit, no card) and create a dedicated API key (`fmk_live_…`) for Postman / Apifox with a spend cap.

### 2. Configure FeedMCP in Postman / Apifox

### Postman

1. Click **Import** at the top left, paste `https://feedmcp.com/openapi.json` and import it as a **Postman Collection**.
2. Open the collection. On the **Authorization** tab, set Auth Type to **Bearer Token** with the token `{{feedmcp_key}}`. Under **Environments**, add the variable `feedmcp_key` with your key as its value, and select that environment.
3. Keep requests on **Inherit auth from parent** so they all send the key. Request URLs should start with `https://api.feedmcp.com` (taken from `servers` in the OpenAPI file).

### Apifox

1. In your team projects, click **Import project**. In an existing project, go to **Project settings → Import data** instead. Pick OpenAPI/Swagger, click **URL import**, then paste `https://feedmcp.com/openapi.json`.
2. In the import options, turn on **Import servers as environments** (this adds `https://api.feedmcp.com`) and **Import security schemes**.
3. In the root folder's auth settings, pick **Bearer Token** and paste your key. Endpoints inherit auth from their parent folder.

### 3. Verify the connection

First send a new request `GET https://api.feedmcp.com/v1/catalog/search?q=tiktok comments`. It needs no key and is free; a list of endpoints means the network works. Then open TikTok trending searches (`GET /v1/tiktok/trends/list`) in the collection and choose Send. If the response has `code: "ok"` plus a `meta.billing` field, your key and billing work. That call costs $0.003.

## Requests to try first

| API request | Price |
| --- | --- |
| `GET /v1/catalog/search?q=youtube transcript` (find endpoints; not in the imported collection) | Free, no key |
| `GET /v1/tiktok/trends/list` (TikTok trending searches) | $0.003 |
| `GET /v1/youtube/videos/transcript/get?url=VIDEO_URL` (YouTube transcript) | $0.006 |
| `GET /v1/tiktok/videos/comments/list?id=VIDEO_ID` (TikTok comments) | $0.003 |

## Tips & guardrails

- Endpoints are grouped by platform after import. Delete the folders for platforms you don't use.
- New endpoints are added over time. In Apifox, add this URL as a data source under **Project settings → Import data → Scheduled import** to keep it in sync. In Postman, import the same URL again to update.
- Before running a batch with Collection Runner or automated tests, add an `X-Max-Price` header (for example `0.05`) on the collection. Requests priced above it are refused and not charged.
- Once a call works, use **</>** (Code) in Postman or **Generate code** in Apifox to get Python, Node.js or curl code.

## Questions

### How much does FeedMCP cost in Postman / Apifox?

Pay per call with no subscription, starting at $0.0005 (most platforms $0.003/call; Xiaohongshu and WeChat $0.03/call). Failed calls are free; $0.10 free trial credit on sign-up.

### How do I prevent Postman / Apifox from overspending?

Set a total spend cap on the API key in the console, and use `X-Max-Price` / `max_price` to cap individual calls.

### Which platforms can Postman / Apifox read through FeedMCP?

All 45 platforms and 311 endpoints: TikTok, YouTube, Instagram, X, Threads, Telegram, Reddit, LinkedIn, Facebook, Pinterest, Meta Ad Library, Google Ads Transparency, Xiaohongshu (RedNote), Douyin, Kuaishou, WeChat Official Accounts, WeChat Channels, WeChat Search, Weibo, Zhihu, Bilibili, JD.com, Taobao, 1688, Pinduoduo, Xianyu (Goofish), Dewu (POIZON), Amazon, eBay, Etsy, Temu, Shopee, AliExpress, Walmart, Alibaba.com, Google Shopping, Shopify, Google Search, Google Trends, Similarweb, Ahrefs, Semrush, SEO Keywords & Backlinks, Web Page Checks and AI answers (GEO). See [all endpoints](https://feedmcp.com/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations).

### How many requests does the import create?

All 311 data endpoints, all GET requests. The free catalog endpoints for search, prices and status (`/v1/catalog/search`, `/v1/catalog/prices`, `/v1/catalog/status`) aren't in the file; add them as new requests if you need them.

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
- [Coze China (now TRAE Lite)](https://feedmcp.com/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：MCP plugin (Resource library), or env variable + REST API (TRAE Lite coding)
- [Qwen (Tongyi / Model Studio)](https://feedmcp.com/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP (Streamable HTTP) or HTTP tool calling
- [Dify & n8n Workflows](https://feedmcp.com/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Dify plugin (Marketplace) / OpenAPI import / HTTP Request node / MCP node
- [Chinese AI clients compatibility list](https://feedmcp.com/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Setup for Trae, CodeBuddy, QwenWork, Dify, Lingma and more

---

HTML version: https://feedmcp.com/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations
