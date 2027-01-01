---
title: "Semrush MCP 服务：2 个接口，让 Claude、Cursor 查网站和关键词 | FeedMCP"
description: "Semrush 远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 2 个 Semrush 接口，每次 $0.0124 起，不需要 Semrush 账号。"
canonical: "https://feedmcp.com/zh/mcp/semrush/"
---
[MCP](../mcp.md) / [Semrush](../apis/semrush.md)


# Semrush 数据 MCP 服务：让 Claude、Cursor 直接查网站和关键词

一行配置把 **Semrush MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **2 个 Semrush 接口**。每次 **$0.0124 起**，按次付费，失败不收费，不需要 Semrush 账号。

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

## 2. 在 AI 里可以覆盖的 2 个 Semrush 接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [Semrush 网站概况](https://feedmcp.com/zh/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `semrush.domains.get` | 一个网站的 Semrush 数据：权威分、每月自然流量和排名词数、流量值多少广告费、付费流量、外链、有多少个网站链接过来、在 AI 回答里的可见度，以及带来最多流量的 10 个词，可选国家 | $0.0124 |
| [Semrush 关键词数据](https://feedmcp.com/zh/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `semrush.keywords.get` | 一个关键词在 Semrush 上的月搜索量、难度、每次点击的广告价、广告竞争度和搜索意图，再给最多 30 个相关词和 30 个问句，每个都带搜索量和难度，可选国家 | $0.0124 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些 Semrush 接口和对应价格」（免费，不扣费）
- 「对比 nike.com、adidas.com 和 puma.com 在美国的自然流量、排名词数和权威分」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装 Semrush MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.0124 起，失败不收费。

### 需要 Semrush 账号吗？

不需要。有 FeedMCP 的 API Key 就能查。

### Semrush MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[Semrush 完整 HTTP API 文档](https://feedmcp.com/zh/apis/semrush/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/semrush/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
