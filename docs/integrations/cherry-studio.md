---
title: "Connect FeedMCP to Cherry Studio (Social Media Data MCP & API) | FeedMCP"
description: "Cherry Studio natively supports Streamable HTTP MCP, making it the easiest no-code desktop client to pair DeepSeek, Claude or GPT with FeedMCP across all 2"
canonical: "https://feedmcp.com/integrations/cherry-studio/"
---
[Integrations](../integrations.md) / Cherry Studio


# Connect FeedMCP to Cherry Studio (Social Media Data MCP & API)

Cherry Studio natively supports Streamable HTTP MCP, making it the easiest no-code desktop client to pair DeepSeek, Claude or GPT with FeedMCP across all 21 platforms.

| Item | Value |
| --- | --- |
| Method | GUI remote MCP (Streamable HTTP) |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| Coverage | 21 platforms · 193 endpoints |
| Billing | Pay per call (from $0.0003), failures free, $0.10 trial credit |

## Setup steps

### 1. Create a spend-capped API key

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) ($0.10 free trial credit, no card) and create a dedicated API key (`fmk_live_…`) for Cherry Studio with a spend cap.

### 2. Configure FeedMCP in Cherry Studio

In Cherry Studio:
1. Open **Settings → MCP Servers → Add Server**.
2. Set Name to `FeedMCP` and Type to **Streamable HTTP**.
3. Set URL to `https://api.feedmcp.com/mcp`.
4. Add Header:

```text
Authorization=Bearer fmk_live_YOUR_KEY
```

5. Save, toggle it on, and enable `FeedMCP` in your chat toolbar.

### 3. Verify the connection

Click the tools icon on the server card; seeing `find`, `describe`, `call` and `account` confirms the connection.

## First prompts to try

| Prompt | Estimated cost |
| --- | --- |
| Search TikTok and Instagram Reels for trending espresso tools | 2 calls, $0.005 |
| Fetch this WeChat Official Account article's stats and comments | 2 calls, $0.04 |
| Compare today's top 10 Douyin and Weibo trends in one table | 2 calls, $0.004 |

## Tips & guardrails

Works best with models that have strong tool-calling support such as Claude Sonnet, GPT-4o or DeepSeek-V3.

## Questions

### How much does FeedMCP cost in Cherry Studio?

Pay per call with no subscription, starting at $0.0003 (most platforms $0.002/call; Xiaohongshu and WeChat $0.02/call). Failed calls are free; $0.10 free trial credit on sign-up.

### How do I prevent Cherry Studio from overspending?

Set a total spend cap on the API key in the console, and use `X-Max-Price` / `max_price` to cap individual calls.

### Which platforms can Cherry Studio read through FeedMCP?

All 21 platforms and 193 endpoints: TikTok, YouTube, Instagram, X, Threads, Telegram, Reddit, LinkedIn, Facebook, Pinterest, Meta Ad Library, Google Ads Transparency, Xiaohongshu (RedNote), Douyin, Kuaishou, WeChat Official Accounts, WeChat Channels, WeChat Search, Weibo, Zhihu and Bilibili. See [all endpoints](https://feedmcp.com/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations).

## Other AI client guides

- [Claude Code](https://feedmcp.com/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (Streamable HTTP)
- [Claude (Desktop / Web)](https://feedmcp.com/integrations/claude/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP server (Streamable HTTP)
- [Cursor](https://feedmcp.com/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`~/.cursor/mcp.json`)
- [OpenAI Codex CLI](https://feedmcp.com/integrations/codex/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`~/.codex/config.toml`)
- [Windsurf](https://feedmcp.com/integrations/windsurf/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Native remote MCP (`mcp_config.json`)
- [ChatGPT (connectors / Custom GPT Actions)](https://feedmcp.com/integrations/chatgpt/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP connector (OAuth sign-in), or Custom GPT Actions (`/openapi.json`)
- [DeepSeek](https://feedmcp.com/integrations/deepseek/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：MCP client (Cherry Studio / Cline) or Function Calling
- [WorkBuddy](https://feedmcp.com/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP (Streamable HTTP) or `agents.md` setup
- [Doubao Work](https://feedmcp.com/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Desktop custom connector (HTTP / OAuth)
- [Qwen (Tongyi / Model Studio)](https://feedmcp.com/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Remote MCP (Streamable HTTP) or HTTP tool calling
- [Dify & n8n Workflows](https://feedmcp.com/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：OpenAPI import / HTTP Request node / MCP node

---

HTML version: https://feedmcp.com/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations
