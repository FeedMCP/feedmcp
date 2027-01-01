---
title: "AI 回答 MCP 服务：14 个接口，去问豆包、DeepSeek 和 ChatGPT | FeedMCP"
description: "AI 回答远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 14 个 AI 回答接口，每次 $0.003 起，不需要这些 AI 的账号。"
canonical: "https://feedmcp.com/zh/mcp/ai_answers/"
---
[MCP](../mcp.md) / [AI 回答](../apis/ai_answers.md)


# AI 回答 MCP 服务：让 Claude、Cursor 去问豆包、DeepSeek 和 ChatGPT

一行配置把 **AI 回答 MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **14 个 AI 回答接口**。每次 **$0.003 起**，按次付费，失败不收费，不需要这些 AI 的账号。

## 1. 一行命令装进你的 AI

### Claude Code

```bash
claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp \
  --header "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Cursor (`~/.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "feedmcp": {
      "url": "https://api.feedmcp.com/mcp",
      "headers": {
        "Authorization": "Bearer fmk_live_你的Key"
      }
    }
  }
}
```

还没有 API Key？到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)用邮箱注册即送 **$0.10 免费试用额度**（不用绑卡），建议为 AI 单独建一把设好花费上限的 Key。更多客户端（WorkBuddy、DeepSeek、豆包工作、ChatGPT、Dify、n8n、OpenClaw）见 [15 个 AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

## 2. 在 AI 里可以覆盖的 14 个 AI 回答接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [ChatGPT 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/chatgpt/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ai_answers.chatgpt.get` | 问 ChatGPT 一个问题，拿到完整回答，以及引用的网页和回答里的链接。用来看你的品牌有没有被提到、AI 参考了哪些网站 | $0.006 |
| [Google AI 概览的回答和来源](https://feedmcp.com/zh/apis/ai_answers/google_ai_overview/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ai_answers.google_ai_overview.get` | 问 Google AI 概览一个问题，拿到完整回答，以及引用的来源；这个词没有出现 AI 概览时会直接告诉你，不收费。用来看你的品牌有没有被提到、AI 参考了哪些网站 | $0.006 |
| [Google AI 模式的回答和来源](https://feedmcp.com/zh/apis/ai_answers/google_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ai_answers.google_ai_mode.get` | 问 Google AI 模式一个问题，拿到完整回答，以及引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站 | $0.006 |
| [Gemini 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/gemini/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ai_answers.gemini.get` | 问 Gemini 一个问题，拿到完整回答，以及引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站 | $0.006 |
| [Perplexity 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/perplexity/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ai_answers.perplexity.get` | 问 Perplexity 一个问题，拿到完整回答，以及引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站 | $0.006 |
| [Copilot 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/copilot/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ai_answers.copilot.get` | 问 Copilot 一个问题，拿到完整回答，以及引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站 | $0.006 |
| [Bing AI 模式的回答和来源](https://feedmcp.com/zh/apis/ai_answers/bing_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ai_answers.bing_ai_mode.get` | 问 Bing AI 模式一个问题，拿到完整回答，以及引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站 | $0.003 |
| [Claude 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/claude/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ai_answers.claude.get` | 问 Claude 一个问题，拿到完整回答，以及它上网搜索时引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站。问的是网页版 | $0.0145 |
| [Grok 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/grok/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ai_answers.grok.get` | 问 Grok 一个问题，拿到完整回答，以及参考的网页和它搜过的词。用来看你的品牌有没有被提到、AI 参考了哪些网站。问的是网页版 | $0.0081 |
| [Meta AI 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/meta_ai/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ai_answers.meta_ai.get` | 问 Meta AI 一个问题，拿到完整回答，以及引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站。就是 Facebook、Instagram 里的那个 AI，问的是网页版 | $0.007 |
| [豆包的回答和来源](https://feedmcp.com/zh/apis/ai_answers/doubao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ai_answers.doubao.get` | 问豆包一个问题，拿到完整回答，以及参考的网页和它搜过的词。用来看你的品牌有没有被提到、AI 参考了哪些网站。问的是网页版，不登录 | $0.0116 |
| [DeepSeek 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/deepseek/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ai_answers.deepseek.get` | 问 DeepSeek 一个问题，拿到完整回答，以及引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站。问的是网页版，不是官方 API | $0.0355 |
| [元宝的回答和来源](https://feedmcp.com/zh/apis/ai_answers/yuanbao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ai_answers.yuanbao.get` | 问元宝一个问题，拿到完整回答，以及引用的网页和回答里展示的视频。用来看你的品牌有没有被提到、AI 参考了哪些网站。问的是网页版 | $0.0355 |
| [千问的回答和来源](https://feedmcp.com/zh/apis/ai_answers/qwen/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ai_answers.qwen.get` | 问千问一个问题，拿到完整回答，以及参考的网页和它搜过的词。用来看你的品牌有没有被提到、AI 参考了哪些网站。问的是网页版 | $0.0116 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些 AI 回答接口和对应价格」（免费，不扣费）
- 「问豆包和 ChatGPT 适合小户型的扫地机器人推荐哪款，把提到的品牌和引用的网站列成表」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装 AI 回答 MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.003 起，失败不收费。

### 需要我自己的 ChatGPT 或 Gemini 账号吗？

不需要。把问题交给 FeedMCP，它去问，再把回答和引用的网页带回来。

### AI 回答 MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[AI 回答 完整 HTTP API 文档](https://feedmcp.com/zh/apis/ai_answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/ai_answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
