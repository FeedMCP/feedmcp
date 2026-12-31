---
title: "eBay 数据 API（2026 第三方）：在售商品搜索、已成交价格和商品详情 | FeedMCP"
description: "不需要 eBay 开发者账号的第三方 API：查最近成交的商品和成交价（$0.006），按成色和价格搜在售商品（$0.006），看单个商品的参数、已售数和卖家好评率（$0.003），支持美、英、德、澳等 13 个国家站。失败不收费。"
canonical: "https://feedmcp.com/zh/apis/ebay/"
---
[数据接口](../apis.md) / eBay


# eBay 数据 API

通过统一第三方 REST API 和远程 MCP 调用 3 个 eBay 公开数据接口，覆盖商品和搜索，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要 eBay 账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 3 个接口

### 商品（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [eBay 商品搜索](https://feedmcp.com/zh/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜 eBay 在售商品：标题、价格、成色、运费、卖家和主图，支持 13 个国家站，可按成色和价格区间筛选，每页 20 个，可往后翻页 | $0.006 |
| [eBay 已成交商品](https://feedmcp.com/zh/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词查 eBay 最近卖出的商品：成交价、运费、成交日期、成色、卖家和主图，支持 13 个国家站，可设往前查多少天，每页 20 个，可往后翻页 | $0.006 |
| [eBay 商品详情](https://feedmcp.com/zh/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个 eBay 商品的标题、价格、成色、一口价还是拍卖、库存、已售数、品牌、类目、参数、图片、所在地、运费，以及卖家评价数和好评率 | $0.003 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [eBay MCP 专属接入页](https://feedmcp.com/zh/mcp/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「这个型号的相机最近 30 天在 eBay 成交多少钱，给我中位数」
- 「在 eBay 英国站搜翻新 iPhone 13，列出价格和卖家」
- 「看看这个 eBay 商品的参数、已售数和卖家好评率（贴上商品链接）」

## 常见问题

### eBay 接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 eBay 账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

商品 ID 是商品链接 /itm/ 后面的数字；也可以直接传商品链接，国家站以链接为准。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 eBay？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个 eBay 商品的价格和规格」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/ebay/](https://feedmcp.com/zh/apis/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
