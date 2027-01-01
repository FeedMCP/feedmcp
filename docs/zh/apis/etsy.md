---
title: "Etsy 数据 API（2026 第三方）：商品搜索、店铺商品、价格、标签和库存 | FeedMCP"
description: "不需要 Etsy 开发者账号的第三方 API：按关键词搜商品，带价格、原价、店铺评分和评价数，可换 16 种币；商品详情带描述、标签、规格、库存和发货国家，每次 $0.006；按店铺名列出一家店的全部商品，每次 $0.003。失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/etsy/"
---
[数据接口](../apis.md) / Etsy


# Etsy 数据 API

通过统一第三方 REST API 和远程 MCP 调用 3 个 Etsy 公开数据接口，覆盖商品和搜索，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要 Etsy 账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 3 个接口

### 商品（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Etsy 商品搜索](https://feedmcp.com/zh/apis/etsy/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜 Etsy 商品：标题、价格、原价、店铺 ID、店铺评分和评价数、主图，可按价格或最新排序，可换币种，每页 20 个，可往后翻页 | $0.006 |
| [Etsy 商品详情](https://feedmcp.com/zh/apis/etsy/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个 Etsy 商品的标题、描述、价格、原价、库存、评分、评价数、规格选项、标签、图片、类目、发货国家和店铺 | $0.006 |
| [Etsy 店铺商品](https://feedmcp.com/zh/apis/etsy/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一家 Etsy 店铺在卖的商品：标题、价格、划线价、主图，以及店铺评分和评价数，可按最新或价格排序，每页最多 48 个 | $0.003 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Etsy MCP 专属接入页](https://feedmcp.com/zh/mcp/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「在 Etsy 搜陶瓷杯，把价格、店铺评分和评价数列成表」
- 「看看这个 Etsy 商品用了哪些标签、有哪些规格（贴上商品链接）」
- 「同类的银戒指在 Etsy 上都卖多少钱」
- 「列出这家 Etsy 店铺最新上架的 50 个商品和价格（贴上店铺链接）」

## 常见问题

### Etsy 接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 Etsy 账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

商品 ID 是商品链接 /listing/ 后面的数字；店铺用店铺名，在链接 /shop/ 后面；也可以直接传链接。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 Etsy？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个 Etsy 商品的价格和规格」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/etsy/](https://feedmcp.com/zh/apis/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
