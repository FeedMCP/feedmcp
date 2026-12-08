---
title: "Connect FeedMCP to Qwen (Tongyi / Model Studio) (Social Media Data MCP & API) | FeedMCP"
description: "Connect Qwen-Agent and MCP-compatible Qwen clients directly to `https://api.feedmcp.com/mcp`, or import `/openapi.json` into Alibaba Cloud Model Studio (Ba"
canonical: "https://feedmcp.com/integrations/qwen/"
---
[Integrations](../integrations.md) / Qwen (Tongyi / Model Studio)


# Connect FeedMCP to Qwen (Tongyi / Model Studio) (Social Media Data MCP & API)

Connect Qwen-Agent and MCP-compatible Qwen clients directly to `https://api.feedmcp.com/mcp`, or import `/openapi.json` into Alibaba Cloud Model Studio (Bailian) for instant tool calling.

| Item | Value |
| --- | --- |
| Method | Remote MCP (Streamable HTTP) or HTTP tool calling |
| MCP URL | `https://api.feedmcp.com/mcp` |
| OpenAPI | https://feedmcp.com/openapi.json |
| Coverage | 21 platforms · 193 endpoints |
| Billing | Pay per call (from $0.0003), failures free, $0.10 trial credit |

## Setup steps

### 1. Create a spend-capped API key

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) ($0.10 free trial credit, no card) and create a dedicated API key (`fmk_live_…`) for Qwen (Tongyi / Model Studio) with a spend cap.

### 2. Configure FeedMCP in Qwen (Tongyi / Model Studio)

In Qwen-Agent or any MCP-enabled Qwen client:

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

In Alibaba Cloud Model Studio (Bailian), import `https://feedmcp.com/openapi.json` as a custom API tool with `Authorization: Bearer fmk_live_…`.

### 3. Verify the connection

Have Qwen call the free `find` tool or `GET /v1/catalog/prices` to confirm connectivity before paid calls.

## First prompts to try

| Prompt | Estimated cost |
| --- | --- |
| Check Xiaohongshu PGY keyword metrics and related terms for skincare | 2 calls, $0.08 |
| Summarize 5 top Zhihu answers comparing wireless noise-canceling headphones | 2 calls, $0.004 |
| Fetch the last 10 videos from this Kuaishou creator | 1 call, $0.02 |

## Tips & guardrails

Qwen pairs cleanly with FeedMCP for bilingual brand sentiment tracking and Chinese creator screening.

## Questions

### How much does FeedMCP cost in Qwen (Tongyi / Model Studio)?

Pay per call with no subscription, starting at $0.0003 (most platforms $0.002/call; Xiaohongshu and WeChat $0.02/call). Failed calls are free; $0.10 free trial credit on sign-up.

### How do I prevent Qwen (Tongyi / Model Studio) from overspending?

Set a total spend cap on the API key in the console, and use `X-Max-Price` / `max_price` to cap individual calls.

### Which platforms can Qwen (Tongyi / Model Studio) read through FeedMCP?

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
- [Doubao Work](https://feedmcp.com/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：Desktop custom connector (HTTP / OAuth)
- [Dify & n8n Workflows](https://feedmcp.com/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)：OpenAPI import / HTTP Request node / MCP node

---

HTML version: https://feedmcp.com/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations
