---
title: "京东 MCP 服务：6 个接口，让 Claude、Cursor 读京东 | FeedMCP"
description: "京东远程 MCP 服务器（Streamable HTTP）：一行命令装进 Claude Code、Cursor、WorkBuddy，调用 6 个京东接口，每次 $0.0038 起，免登录无封号风险。"
canonical: "https://feedmcp.com/zh/mcp/jd/"
---
[MCP](../mcp.md) / [京东](../apis/jd.md)


# 京东 MCP 服务：让 Claude、Cursor 与 AI 直接读京东数据

一行配置把 **京东 MCP 服务**（基于 FeedMCP 远程 Streamable HTTP 端点 `https://api.feedmcp.com/mcp`）装进 Claude Code、Cursor、Codex、WorkBuddy 或 DeepSeek，直接用自然语言调用 **6 个京东公开数据接口**。每次 **$0.0038 起**，按次付费，失败不收费，无需京东账号或 Cookie。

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

## 2. 在 AI 里可以覆盖的 6 个京东接口

| 接口 | ID | 能拿到什么 | 每次价格 |
| --- | --- | --- | --- |
| [京东商品搜索](https://feedmcp.com/zh/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `jd.products.search` | 按关键词搜京东商品：标题、价格、评价数、好评率、店铺、是否自营、促销和主图，每页 20 个，可往后翻页 | $0.03 |
| [京东商品详情](https://feedmcp.com/zh/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `jd.products.get` | 一个京东商品的标题、价格、品牌、是否有货、店铺、是不是京东自营、各规格的商品 ID 和图片、型号条码等参数，多数还带评价数、好评率和服务保障 | $0.01 |
| [京东商品各规格价格和库存](https://feedmcp.com/zh/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `jd.products.skus.list` | 一个京东商品的每个规格（SKU）各一条：规格名、价格、秒杀或补贴价、有没有货、库存、限购、配送时效、图片和店铺。按返回的规格数计费 | $0.0038/条（每次 $0.0038–0.076） |
| [京东商品评价](https://feedmcp.com/zh/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `jd.products.reviews.list` | 一个京东商品的买家评价：内容、星级、时间、买的规格、图片、视频和追评，可只看好评、差评、有图或有追评的，每页约 10 条，可往后翻页 | $0.025 |
| [京东店铺的商品](https://feedmcp.com/zh/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `jd.shops.products.list` | 一家京东店铺在卖的全部商品：标题、链接、主图、店铺名和是不是自营，新上架的在前，每页约 20 个，可往后翻页。不含价格，要价格请拿 id 查京东商品详情 | $0.0079 |
| [京东商品详情图](https://feedmcp.com/zh/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) | `jd.products.images.get` | 一个京东商品详情页里的全部长图，按页面顺序给出图片链接，一次给全 | $0.025 |

## 3. 装好后直接对 AI 这样说

- 「用 FeedMCP 的 `find` 免费查一下有哪些京东接口和对应价格」（免费，不扣费）
- 「调用 `jd.products.search` 帮我拉取数据并整理成 Markdown 表格，单次最高花费限制在 $0.03」
- 「查一下我当前的 FeedMCP 余额还剩多少」（调用 `account`，免费）

## 常见问题

### 怎么在 Claude Code 或 Cursor 中安装京东 MCP 服务？

在 Claude Code 中运行 `claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"`，或在 Cursor 的 `~/.cursor/mcp.json` 中填入远程地址 `https://api.feedmcp.com/mcp`。ChatGPT、Claude 的连接器只填地址，用 OAuth 登录授权，不用 Key。寻找接口和查价格（`find`、`describe`）免费；调用数据接口（`call`）按次计费，每次 $0.0038 起，失败不收费。

### 使用京东 MCP 需要我自己的京东账号或 Cookie 吗？

不需要。FeedMCP 是托管在云端的远程 Streamable HTTP MCP 服务，只读取公开数据，不需要你的个人账号、扫码或浏览器 Cookie，绝无封号风险。

### 京东 MCP 支持哪些 AI 客户端？

支持 Claude Code、Claude Desktop、Cursor、Codex、Windsurf、Cherry Studio、WorkBuddy、DeepSeek、豆包工作、Dify、n8n、OpenClaw（龙虾）和 Google Antigravity。详见 [AI 客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)。

相关页面：[京东 完整 HTTP API 文档](https://feedmcp.com/zh/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [MCP 服务总览](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [全部价格表](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp) · [问题解答](https://feedmcp.com/zh/answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp)

---

网页版: https://feedmcp.com/zh/mcp/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-mcp
