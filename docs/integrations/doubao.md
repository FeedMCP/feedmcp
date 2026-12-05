---
title: "Connect FeedMCP to Doubao & Coze (Social Media Data MCP & API) | FeedMCP"
description: "Import FeedMCP's `/openapi.json` or HTTP endpoints as a custom plugin in Coze so Doubao bots and workflows can query live data from all 21 platforms."
canonical: "https://feedmcp.com/integrations/doubao/"
---
[Integrations](../integrations.md) / Doubao & Coze


# Connect FeedMCP to Doubao & Coze (Social Media Data MCP & API)

Import FeedMCP's `/openapi.json` or HTTP endpoints as a custom plugin in Coze so Doubao bots and workflows can query live data from all 21 platforms.

| Item | Value |
| --- | --- |
| Method | Coze plugin / OpenAPI import + MCP |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| Coverage | 21 platforms · 193 endpoints |
| Billing | Pay per call (from $0.0003), failures free, $0.10 trial credit |

## Setup steps

### 1. Create a spend-capped API key

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) ($0.10 free trial credit, no card) and create a dedicated API key (`fmk_live_…`) for Doubao & Coze with a spend cap.

### 2. Configure FeedMCP in Doubao & Coze

1. In Coze, go to **Library → Plugins → Create Plugin (from OpenAPI / existing service)**.
2. Set Base URL to `https://api.feedmcp.com`, Auth to **Header**, key `Authorization`, value `Bearer fmk_live_YOUR_KEY`.
3. Import `https://feedmcp.com/openapi.json` (or select only the specific endpoints your bot needs).
4. Test, publish and attach the plugin to your bot or workflow.

### 3. Verify the connection

Run `GET /v1/douyin/trends/list` ($0.002) in Coze's plugin tester and confirm `code: "ok"`.

## First prompts to try

| Prompt | Estimated cost |
| --- | --- |
| Run a daily workflow that pulls Douyin, Weibo and TikTok trends into a team digest | Automated workflow |
| Take any WeChat article URL and generate a summary card with read/like stats | 2 calls, $0.04 |
| Take any Douyin video URL and cluster the top 3 pages of comments | 3 calls, $0.006 |

## Tips & guardrails

Pass `X-Max-Price` in Coze workflow nodes to guard loops against unexpected spend.

## Questions

### How much does FeedMCP cost in Doubao & Coze?

Pay per call with no subscription, starting at $0.0003 (most platforms $0.002/call; Xiaohongshu and WeChat $0.02/call). Failed calls are free; $0.10 free trial credit on sign-up.

### How do I prevent Doubao & Coze from overspending?

Set a total spend cap on the API key in the console, and use `X-Max-Price` / `max_price` to cap individual calls.

### Which platforms can Doubao & Coze read through FeedMCP?

All 21 platforms and 193 endpoints: TikTok, YouTube, Instagram, X, Threads, Telegram, Reddit, LinkedIn, Facebook, Pinterest, Meta Ad Library, Google Ads Transparency, Xiaohongshu (RedNote), Douyin, Kuaishou, WeChat Official Accounts, WeChat Channels, WeChat Search, Weibo, Zhihu and Bilibili. See [all endpoints](https://feedmcp.com/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations).

## Other AI client guides

- [Claude Code](https://feedmcp.com/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (Streamable HTTP)
- [Claude (Desktop / Web)](https://feedmcp.com/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP server (Streamable HTTP)
- [Cursor](https://feedmcp.com/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`~/.cursor/mcp.json`)
- [OpenAI Codex CLI](https://feedmcp.com/integrations/codex/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`~/.codex/config.toml`)
- [Windsurf](https://feedmcp.com/integrations/windsurf/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`mcp_config.json`)
- [Cherry Studio](https://feedmcp.com/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：GUI remote MCP (Streamable HTTP)
- [ChatGPT (connectors / Custom GPT Actions)](https://feedmcp.com/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP connector (OAuth sign-in), or Custom GPT Actions (`/openapi.json`)
- [DeepSeek](https://feedmcp.com/integrations/deepseek/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：MCP client (Cherry Studio / Cline) or Function Calling
- [WorkBuddy](https://feedmcp.com/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP (Streamable HTTP) or `agents.md` setup
- [Qwen (Tongyi / Model Studio)](https://feedmcp.com/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP (Streamable HTTP) or HTTP tool calling
- [Dify & n8n Workflows](https://feedmcp.com/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：OpenAPI import / HTTP Request node / MCP node

---

HTML version: https://feedmcp.com/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations
