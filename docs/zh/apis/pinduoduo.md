---
title: "拼多多数据 API（2026 第三方）：按关键词搜商品价格、券后价、销量和店铺商品 | FeedMCP"
description: "不需要拼多多账号的第三方数据 API：按关键词搜商品，带拼团价、券后到手价、销量、库存和店铺，可按销量或价格排序（每页 20 条，$0.025）；按店铺 ID 列出在卖的商品（$0.025）；一次查 50 个商品在不在百亿补贴里（$0.0093）。失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/pinduoduo/"
---
[数据接口](../apis.md) / 拼多多


# 拼多多数据 API

通过统一第三方 REST API 和远程 MCP 调用 3 个拼多多公开数据接口，覆盖商品和搜索，每次 **$0.0093 起**，纯按次付费（无月费）、**失败不收费**。不需要拼多多账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 3 个接口

### 商品（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [拼多多商品搜索](https://feedmcp.com/zh/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜拼多多商品：标题、拼团价、券后到手价、销量、库存、店铺、标签和主图，可按销量或价格排序，每页 20 个，最多 10 页 | $0.025 |
| [拼多多百亿补贴查询](https://feedmcp.com/zh/apis/pinduoduo/products/subsidy/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一批拼多多商品现在在不在百亿补贴里，一次最多 50 个，不管传几个都是一次的价。只回答在不在，不含标题和价格 | $0.0093 |
| [拼多多店铺的商品](https://feedmcp.com/zh/apis/pinduoduo/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一家拼多多店铺在卖的商品：标题、拼团价、原价和主图，每页最多 20 个，可往后翻页 | $0.025 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [拼多多 MCP 专属接入页](https://feedmcp.com/zh/mcp/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「在拼多多搜保温杯，按销量排序，列出拼团价、券后价和店铺」
- 「看看这家拼多多店铺在卖什么，按价格排个表（给店铺 ID）」
- 「同一款蓝牙耳机，京东和拼多多各卖多少钱」
- 「在拼多多搜保温杯，看看前 20 个里哪些在百亿补贴里」

## 常见问题

### 拼多多接口多少钱？

每次 $0.0093 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要拼多多账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

商品 ID 是商品链接里 goods_id= 后面的数字；店铺 ID 是搜索结果里的 shop.id，也可以传带 mall_id= 的店铺链接。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读拼多多？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个拼多多商品的价格和规格」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/pinduoduo/](https://feedmcp.com/zh/apis/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
