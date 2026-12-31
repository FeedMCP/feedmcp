---
title: "eBay MCP 服务：3 个接口，让 Claude、Cursor 读 eBay | FeedMCP"
description: "eBay 远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 3 个 eBay 接口，每次 $0.003 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/ebay/"
---
[MCP](../mcp.md) / [eBay](../apis/ebay.md)


# eBay MCP 服务：让 Claude、Cursor 与 AI 直接读 eBay 数据

一行配置把 **eBay MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **3 个 eBay 公开数据接口**。每次 **$0.003 起**，按次付费，失败不收费，无需 eBay 账号或 Cookie。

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

## 2. 在 AI 里可以覆盖的 3 个 eBay 接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [eBay 商品搜索](https://feedmcp.com/zh/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ebay.products.search` | 按关键词搜 eBay 在售商品：标题、价格、成色、运费、卖家和主图，支持 13 个国家站，可按成色和价格区间筛选，每页 20 个，可往后翻页 | $0.006 |
| [eBay 已成交商品](https://feedmcp.com/zh/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ebay.products.sold.search` | 按关键词查 eBay 最近卖出的商品：成交价、运费、成交日期、成色、卖家和主图，支持 13 个国家站，可设往前查多少天，每页 20 个，可往后翻页 | $0.006 |
| [eBay 商品详情](https://feedmcp.com/zh/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `ebay.products.get` | 一个 eBay 商品的标题、价格、成色、一口价还是拍卖、库存、已售数、品牌、类目、参数、图片、所在地、运费，以及卖家评价数和好评率 | $0.003 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些 eBay 接口和对应价格」（免费，不扣费）
- 「调用 `ebay.products.search` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.006」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装 eBay MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.003 起，失败不收费。

### 使用 eBay MCP 需要我自己的 eBay 账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### eBay MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[eBay 完整 HTTP API 文档](https://feedmcp.com/zh/apis/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
