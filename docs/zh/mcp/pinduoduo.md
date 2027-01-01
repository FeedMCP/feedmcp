---
title: "拼多多 MCP 服务：3 个接口，让 Claude、Cursor 读拼多多 | FeedMCP"
description: "拼多多远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 3 个拼多多接口，每次 $0.0093 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/pinduoduo/"
---
[MCP](../mcp.md) / [拼多多](../apis/pinduoduo.md)


# 拼多多 MCP 服务：让 Claude、Cursor 与 AI 直接读拼多多数据

一行配置把 **拼多多 MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **3 个拼多多公开数据接口**。每次 **$0.0093 起**，按次付费，失败不收费，无需拼多多账号或 Cookie。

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

## 2. 在 AI 里可以覆盖的 3 个拼多多接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [拼多多商品搜索](https://feedmcp.com/zh/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `pinduoduo.products.search` | 按关键词搜拼多多商品：标题、拼团价、券后到手价、销量、库存、店铺、标签和主图，可按销量或价格排序，每页 20 个，最多 10 页 | $0.025 |
| [拼多多百亿补贴查询](https://feedmcp.com/zh/apis/pinduoduo/products/subsidy/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `pinduoduo.products.subsidy.list` | 一批拼多多商品现在在不在百亿补贴里，一次最多 50 个，不管传几个都是一次的价。只回答在不在，不含标题和价格 | $0.0093 |
| [拼多多店铺的商品](https://feedmcp.com/zh/apis/pinduoduo/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `pinduoduo.shops.products.list` | 一家拼多多店铺在卖的商品：标题、拼团价、原价和主图，每页最多 20 个，可往后翻页 | $0.025 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些拼多多接口和对应价格」（免费，不扣费）
- 「调用 `pinduoduo.products.search` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.025」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装拼多多 MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.0093 起，失败不收费。

### 使用拼多多 MCP 需要我自己的拼多多账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### 拼多多 MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[拼多多 完整 HTTP API 文档](https://feedmcp.com/zh/apis/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
