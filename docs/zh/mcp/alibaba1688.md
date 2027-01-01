---
title: "1688 MCP 服务：9 个接口，让 Claude、Cursor 读1688 | FeedMCP"
description: "1688远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 9 个1688接口，每次 $0.006 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/alibaba1688/"
---
[MCP](../mcp.md) / [1688](../apis/alibaba1688.md)


# 1688 MCP 服务：让 Claude、Cursor 与 AI 直接读1688数据

一行配置把 **1688 MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **9 个1688公开数据接口**。每次 **$0.006 起**，按次付费，失败不收费，无需1688账号或 Cookie。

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

## 2. 在 AI 里可以覆盖的 9 个1688接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [1688 商品搜索](https://feedmcp.com/zh/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `alibaba1688.products.search` | 按关键词搜 1688 的批发货源：标题、起批价、起订量、销量、复购率、供应商和主图，可按价格区间和城市筛选，每页 20 个，可往后翻页 | $0.01 |
| [1688 商品详情](https://feedmcp.com/zh/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `alibaba1688.products.get` | 一个 1688 商品的标题、价格区间、起订量、库存、销量、各规格的价格和库存、商品参数、图片、发货地、运费和供应商 | $0.01 |
| [1688 商品评价](https://feedmcp.com/zh/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `alibaba1688.products.reviews.list` | 一个 1688 商品的买家评价：内容、星级、时间、买的规格和件数、晒图，可只看好评、中评、差评、有图或有文字的，每页最多 20 条 | $0.025 |
| [1688 以图搜货](https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `alibaba1688.products.image.search` | 传一张商品图片的链接，在 1688 找最像的 5 个货源：标题、价格、起订量、成交数、供应商和主图 | $0.025 |
| [1688 店铺资料](https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `alibaba1688.shops.get` | 一家 1688 店铺的名称、服务评分、粉丝数、开店年数、实力商家和超级工厂标识、买家印象标签和基本信息，传店里任意一个商品的链接也能查 | $0.006 |
| [1688 店铺的商品](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `alibaba1688.shops.products.list` | 一家 1688 店铺在卖的商品：标题、价格、原价、起订量、销量、上架时间和主图，可按销量、价格或上新排序，每页 40 个，最多 10 页 | $0.025 |
| [1688 工厂搜索](https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `alibaba1688.factories.search` | 按产品词找 1688 的源头工厂：店名、所在地、主营产品、厂房面积、员工人数、开店年数、回头率、响应率、履约率、验厂和认证、榜单名次，以及几个代表商品，每页约 20 家，可往后翻页 | $0.025 |
| [1688 工厂的商品](https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `alibaba1688.factories.products.list` | 一家 1688 工厂在卖的商品：标题、价格、按数量的阶梯价、起订量、近一年销量、上架时间、特点标签和主图，每页 20 个，最多 10 页 | $0.0079 |
| [1688 工厂档案](https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `alibaba1688.factories.get` | 一家 1688 工厂的地址、成立时间、员工人数、厂房面积、产线和设备、年交易额、加工方式、起订量、认证和验厂、回头率、响应率、履约率、榜单名次和工商登记 | $0.006 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些1688接口和对应价格」（免费，不扣费）
- 「调用 `alibaba1688.products.search` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.01」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装1688 MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.006 起，失败不收费。

### 使用1688 MCP 需要我自己的1688账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### 1688 MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[1688 完整 HTTP API 文档](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
