---
title: "亚马逊 MCP 服务：9 个接口，让 Claude、Cursor 读亚马逊 | FeedMCP"
description: "亚马逊远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 9 个亚马逊接口，每次 $0.003 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/amazon/"
---
[MCP](../mcp.md) / [亚马逊](../apis/amazon.md)


# 亚马逊 MCP 服务：让 Claude、Cursor 与 AI 直接读亚马逊数据

一行配置把 **亚马逊 MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **9 个亚马逊公开数据接口**。每次 **$0.003 起**，按次付费，失败不收费，无需亚马逊账号或 Cookie。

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

## 2. 在 AI 里可以覆盖的 9 个亚马逊接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [亚马逊商品搜索](https://feedmcp.com/zh/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `amazon.products.search` | 按关键词搜亚马逊商品：标题、价格、原价、评分、评价数和主图，支持 11 个国家站，每页 10 个，可往后翻页 | $0.01 |
| [亚马逊商品详情](https://feedmcp.com/zh/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `amazon.products.get` | 一个亚马逊商品的标题、品牌、价格、原价、评分、评价数、是否有货、类目、畅销榜排名、卖点、图片和卖家 | $0.006 |
| [亚马逊商品历史价格](https://feedmcp.com/zh/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `amazon.products.price_history.get` | 一个亚马逊商品过去的价格走势：一天一行，分购物车价、亚马逊自营价、第三方新品最低价和 FBA 新品最低价，附有记录以来的最低价、最高价和出现日期，以及当前价格、评分和是否有货，最多能看 10 年 | $0.025 |
| [亚马逊各卖家报价](https://feedmcp.com/zh/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `amazon.products.offers.list` | 一个亚马逊美国站商品有哪些卖家在卖：每个卖家的价格、成色、发货方、配送说明、店铺评分和好评率，以及哪个是默认下单的卖家（Buy Box），一次约 10 条 | $0.025 |
| [亚马逊商品库存](https://feedmcp.com/zh/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `amazon.products.stock.get` | 一个亚马逊美国站商品的默认卖家现在还剩多少件：能数清时给确切件数，卖家限购或不少于 999 件时给下限，还有每人限购几件。不含标题和价格 | $0.0087 |
| [亚马逊卖家的商品](https://feedmcp.com/zh/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `amazon.sellers.products.list` | 一个亚马逊美国站卖家在卖的商品：标题、价格、划线价、评分、近一个月销量、促销标签和主图，每页约 16 个，可往后翻页 | $0.003 |
| [亚马逊商品评价](https://feedmcp.com/zh/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `amazon.products.reviews.list` | 一个亚马逊商品页上展示的买家评价：标题、内容、星级、时间、有用数，以及是否已验证购买，通常十条左右 | $0.006 |
| [亚马逊畅销榜](https://feedmcp.com/zh/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `amazon.bestsellers.list` | 一个类目的亚马逊畅销榜：名次、商品、价格、评分、评价数和主图，每页 20 个，可往后翻页 | $0.006 |
| [亚马逊类目商品](https://feedmcp.com/zh/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `amazon.categories.products.list` | 一个亚马逊美国站类目下的商品：标题、价格、评分、评价数、近一个月销量、是不是广告位、类目排名和主图，每页 24 个，可往后翻页 | $0.03 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些亚马逊接口和对应价格」（免费，不扣费）
- 「调用 `amazon.products.search` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.01」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装亚马逊 MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.003 起，失败不收费。

### 使用亚马逊 MCP 需要我自己的亚马逊账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### 亚马逊 MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[亚马逊 完整 HTTP API 文档](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
