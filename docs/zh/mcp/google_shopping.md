---
title: "Google 购物 MCP 服务：4 个接口，让 Claude、Cursor 读 Google 购物 | FeedMCP"
description: "Google 购物远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 4 个 Google 购物接口，每次 $0.003 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/google_shopping/"
---
[MCP](../mcp.md) / [Google 购物](../apis/google_shopping.md)


# Google 购物 MCP 服务：让 Claude、Cursor 与 AI 直接读 Google 购物数据

一行配置把 **Google 购物 MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **4 个 Google 购物公开数据接口**。每次 **$0.003 起**，按次付费，失败不收费，无需 Google 购物账号或 Cookie。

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

## 2. 在 AI 里可以覆盖的 4 个 Google 购物接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [Google 购物搜索](https://feedmcp.com/zh/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google_shopping.products.search` | 按关键词搜 Google 购物，一次比较多个商家的价格：标题、价格、划线价、商家、评分、评价数、配送说明、优惠标签和主图，支持 42 个国家和地区，可按价格区间筛选，每页 20–40 个 | $0.003 |
| [Google 购物各店报价](https://feedmcp.com/zh/apis/google_shopping/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google_shopping.products.offers.list` | 同一个商品在 Google 购物上有哪些商家在卖：每家的价格、是否有货、是不是二手、运费、退货说明和商家链接，第一页约 13 家，之后每页约 10 家，支持 42 个国家和地区 | $0.003 |
| [Google 购物商品评价](https://feedmcp.com/zh/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google_shopping.products.reviews.list` | 一个 Google 购物商品的买家评价，Google 把各家网站的评价合在一起：标题、内容、星级、大概日期、评价者和来自哪个网站，可按星级筛选、按最新排序，每页 20 条 | $0.003 |
| [Google 购物历史价格](https://feedmcp.com/zh/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `google_shopping.products.price_history.get` | 一个 Google 购物商品近一年在各家店的价格走势：每家店的最新价、最低价、最高价和出现日期，以及每次变价的日期和价格，一般 3–5 家店，支持 42 个国家和地区 | $0.003 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些 Google 购物接口和对应价格」（免费，不扣费）
- 「调用 `google_shopping.products.search` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.003」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装 Google 购物 MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.003 起，失败不收费。

### 使用 Google 购物 MCP 需要我自己的 Google 购物账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### Google 购物 MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[Google 购物 完整 HTTP API 文档](https://feedmcp.com/zh/apis/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
