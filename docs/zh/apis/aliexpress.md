---
title: "速卖通数据 API（2026 第三方）：商品搜索、价格、规格库存、运费和买家评价 | FeedMCP"
description: "不需要速卖通账号或开放平台资格的第三方 API，每次 $0.006：按关键词搜商品，可按销量或价格排序；商品详情带各规格的价格和库存、运费、发货地和店铺，可选送达国家和币种；买家评价带英文译文、原文和晒图，可往后翻页。失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/aliexpress/"
---
[数据接口](../apis.md) / 速卖通


# 速卖通数据 API

通过统一第三方 REST API 和远程 MCP 调用 3 个速卖通公开数据接口，覆盖商品、评价和搜索，每次 **$0.006 起**，纯按次付费（无月费）、**失败不收费**。不需要速卖通账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 3 个接口

### 商品和评价（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [速卖通商品搜索](https://feedmcp.com/zh/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜速卖通商品：标题、价格、原价、评分、销量和图片，可按销量或价格排序，一次约 20 个，没有下一页 | $0.006 |
| [速卖通商品详情](https://feedmcp.com/zh/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个速卖通商品的标题、描述、价格、原价、评分、评价数、销量、各规格的价格和库存、运费和发货地、参数、图片、视频和店铺，可选送到哪个国家、用哪种币 | $0.006 |
| [速卖通商品评价](https://feedmcp.com/zh/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个速卖通商品的买家评价：英文译文和原文、星级、日期、买的规格、买家国家、图片、有用数和追评，每页 20 条，可往后翻页 | $0.006 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [速卖通 MCP 专属接入页](https://feedmcp.com/zh/mcp/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「在速卖通搜手机壳，按销量排，列出价格、评分和销量」
- 「看看这个速卖通商品每个规格的价格、库存和运费（贴上商品链接）」
- 「读一下这个速卖通商品的评价，按国家归纳大家抱怨什么」

## 常见问题

### 速卖通接口多少钱？

每次 $0.006 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要速卖通账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

商品 ID 是商品链接 /item/ 后面的数字；也可以直接传商品链接。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读速卖通？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个速卖通商品的评价」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/aliexpress/](https://feedmcp.com/zh/apis/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
