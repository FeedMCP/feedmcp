---
title: "Connect FeedMCP to WorkBuddy (Social Media Data MCP & API) | FeedMCP"
description: "Add FeedMCP (`https://api.feedmcp.com/mcp`) to WorkBuddy or any MCP-enabled workspace agent to automate Xiaohongshu research, Douyin creator vetting, WeCha"
canonical: "https://feedmcp.com/integrations/workbuddy/"
---
[Integrations](../integrations.md) / WorkBuddy


# Connect FeedMCP to WorkBuddy (Social Media Data MCP & API)

Add FeedMCP (`https://api.feedmcp.com/mcp`) to WorkBuddy or any MCP-enabled workspace agent to automate Xiaohongshu research, Douyin creator vetting, WeChat monitoring and global ad tracking.

| Item | Value |
| --- | --- |
| Method | Remote MCP (Streamable HTTP) or `agents.md` setup |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| Coverage | 21 platforms · 193 endpoints |
| Billing | Pay per call (from $0.0003), failures free, $0.10 trial credit |

## Setup steps

### 1. Create a spend-capped API key

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) ($0.10 free trial credit, no card) and create a dedicated API key (`fmk_live_…`) for WorkBuddy with a spend cap.

### 2. Configure FeedMCP in WorkBuddy

Add a custom remote MCP server in WorkBuddy:

| Field | Value |
| --- | --- |
| Server name | `feedmcp` |
| Transport | `Streamable HTTP` |
| Server URL | `https://api.feedmcp.com/mcp` |
| Header | `Authorization: Bearer fmk_live_YOUR_KEY` |

Or paste this instruction directly to your agent:

> Read https://feedmcp.com/agents.md and set up FeedMCP in this workspace.

### 3. Verify the connection

Ask WorkBuddy to call the free `find` tool for "TikTok comments" to confirm tool discovery before running paid calls.

## First prompts to try

| Prompt | Estimated cost |
| --- | --- |
| Check Ocean Engine 30-day trends and audience demographics for outdoor jackets | 2 calls, $0.008 |
| Fetch this competitor's last 10 Xiaohongshu notes and summarize winning hooks | 1 call, $0.02 |
| Compare this brand's active ads across Meta and TikTok Ad Libraries | 2 calls, $0.008 |

## Tips & guardrails

Ideal for marketing and growth teams: issue one spend-capped key per workspace agent so budgets stay predictable.

## Questions

### How much does FeedMCP cost in WorkBuddy?

Pay per call with no subscription, starting at $0.0003 (most platforms $0.002/call; Xiaohongshu and WeChat $0.02/call). Failed calls are free; $0.10 free trial credit on sign-up.

### How do I prevent WorkBuddy from overspending?

Set a total spend cap on the API key in the console, and use `X-Max-Price` / `max_price` to cap individual calls.

### Which platforms can WorkBuddy read through FeedMCP?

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
- [Doubao Work](https://feedmcp.com/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Desktop custom connector (HTTP / OAuth)
- [Qwen (Tongyi / Model Studio)](https://feedmcp.com/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP (Streamable HTTP) or HTTP tool calling
- [Dify & n8n Workflows](https://feedmcp.com/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：OpenAPI import / HTTP Request node / MCP node

---

HTML version: https://feedmcp.com/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations
