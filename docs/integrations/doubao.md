---
title: "Connect FeedMCP to Doubao Work (Social Media Data MCP & API) | FeedMCP"
description: "Add FeedMCP as a custom connector in the Doubao Work desktop app, then sign in through your browser to query public social media data in a work task."
canonical: "https://feedmcp.com/integrations/doubao/"
---
[Integrations](../integrations.md) / Doubao Work


# Connect FeedMCP to Doubao Work (Social Media Data MCP & API)

Add FeedMCP as a custom connector in the Doubao Work desktop app, then sign in through your browser to query public social media data in a work task.

| Item | Value |
| --- | --- |
| Method | Desktop custom connector (HTTP / OAuth) |
| MCP URL | `https://api.feedmcp.com/mcp` |
| Coverage | 21 platforms · 193 endpoints |
| Billing | Pay per call (from $0.0003), failures free, $0.10 trial credit |

## Setup steps

### 1. Configure FeedMCP in Doubao Work

1. Open Doubao Work on desktop. In Plugins or Connectors, choose **Add → New custom connector**.
2. Name it `FeedMCP`, choose `HTTP`, and enter `https://api.feedmcp.com/mcp` as the server URL. Leave custom headers blank and save.
3. Choose **Authorize**, sign in to FeedMCP and approve access in your browser, then enable the connector in Doubao Work.

### 2. Verify the connection

Start a work task in Local Computer mode, enable FeedMCP and use free tool discovery to look up Douyin trends. Check that it returns the endpoint and price.

## First prompts to try

| Prompt | Estimated cost |
| --- | --- |
| Use FeedMCP to get today’s Douyin trends and suggest three content topics | 1 call, $0.002 |
| Use FeedMCP to read this WeChat article and summarize the main points (paste its URL) | 1 call, $0.02 |

## Tips & guardrails

Use the custom connector in Local Computer mode in the desktop app. See the [Doubao Work help center](https://www.doubao.com/work/docs/zh-cn/articles/705018132598-plugins) for connector management.

## Questions

### How much does FeedMCP cost in Doubao Work?

Pay per call with no subscription, starting at $0.0003 (most platforms $0.002/call; Xiaohongshu and WeChat $0.02/call). Failed calls are free; $0.10 free trial credit on sign-up.

### How do I prevent Doubao Work from overspending?

Ask the assistant to check the price with free tool discovery before approving a paid call. Use `max_price` to set a per-call limit.

### Which platforms can Doubao Work read through FeedMCP?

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

---

> Live page: [https://feedmcp.com/integrations/doubao/](https://feedmcp.com/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-integrations)
