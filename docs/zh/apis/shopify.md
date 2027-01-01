---
title: "Shopify 店铺数据 API（2026 第三方）：独立站全部商品、价格、规格和上新 | FeedMCP"
description: "第三方 Shopify 数据 API，每次 $0.003：传店铺网址，列出一家独立站的全部商品，新上架的在前，带价格、划线价、每个规格的 SKU 和是否有货、品牌、标签、描述、图片和上架时间，每页最多 100 个。不需要店铺授权，失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/shopify/"
---
[数据接口](../apis.md) / Shopify


# Shopify 数据 API

通过统一第三方 REST API 和远程 MCP 调用 1 个 Shopify 公开数据接口，覆盖商品，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要 Shopify 账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/shopify/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 1 个接口

### 商品（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Shopify 店铺商品](https://feedmcp.com/zh/apis/shopify/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一家 Shopify 店铺（独立站）的全部商品，新上架的在前：标题、价格、划线价、每个规格的价格、SKU 和是否有货、品牌、类型、标签、描述、图片和上架时间，每页最多 100 个 | $0.003 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Shopify MCP 专属接入页](https://feedmcp.com/zh/mcp/shopify/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「列出这家独立站的全部商品和价格（贴上店铺网址）」
- 「这家 Shopify 店铺最近上了哪些新品」
- 「对比这两家独立站同类商品的价格和折扣」

## 常见问题

### Shopify 接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 Shopify 账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

传店铺网址就行，例如 allbirds.com；也可以传 myshopify.com 域名或店名。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 Shopify？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个 Shopify 商品的价格和规格」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/shopify/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/shopify/](https://feedmcp.com/zh/apis/shopify/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
