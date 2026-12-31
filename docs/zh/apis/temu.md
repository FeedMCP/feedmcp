---
title: "Temu 数据 API（2026 第三方）：商品搜索、价格、销量和规格库存 | FeedMCP"
description: "不需要 Temu 账号的第三方 API（美国站）：按关键词搜商品，带价格、评分和销量，可按销量或价格排序（$0.006）；商品详情带各规格的价格和库存、参数、视频和店铺总销量（$0.01）。失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/temu/"
---
[数据接口](../apis.md) / Temu


# Temu 数据 API

通过统一第三方 REST API 和远程 MCP 调用 2 个 Temu 公开数据接口，覆盖商品和搜索，每次 **$0.006 起**，纯按次付费（无月费）、**失败不收费**。不需要 Temu 账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 2 个接口

### 商品（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Temu 商品搜索](https://feedmcp.com/zh/apis/temu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜 Temu 美国站商品：标题、价格、原价、评分、评价数、销量、店铺 ID 和主图，可按销量、最新或价格排序，一次约 20 个，没有下一页 | $0.006 |
| [Temu 商品详情](https://feedmcp.com/zh/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个 Temu 商品的标题、价格、原价、评分、评价数、销量、类目、各规格的价格和库存、参数、图片、视频，以及店铺评分、粉丝数和总销量 | $0.01 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Temu MCP 专属接入页](https://feedmcp.com/zh/mcp/temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「在 Temu 搜水杯，按销量排，列出价格和评分」
- 「看看这个 Temu 商品每个规格的价格和库存（贴上商品链接）」
- 「同一类手机壳，Temu 和亚马逊的价格差多少」

## 常见问题

### Temu 接口多少钱？

每次 $0.006 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 Temu 账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

商品 ID 是商品链接里 goods_id= 后面或 -g- 后面的数字；也可以直接传商品链接。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 Temu？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个 Temu 商品的价格和规格」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/temu/](https://feedmcp.com/zh/apis/temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
