---
title: "沃尔玛数据 API（2026 第三方）：商品搜索、详情、类目商品和买家评价 | FeedMCP"
description: "不需要沃尔玛开发者账号的第三方 API（美国站），每次 $0.006：按关键词搜商品，带价格、原价、评分、是否有货和卖家；买家评价一次最多 40 条，带标题、星级、有用数和是否已验证购买。商品详情和整个类目的商品每次 $0.003。失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/walmart/"
---
[数据接口](../apis.md) / 沃尔玛


# 沃尔玛数据 API

通过统一第三方 REST API 和远程 MCP 调用 4 个沃尔玛公开数据接口，覆盖商品、评价和搜索，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要沃尔玛账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 4 个接口

### 商品和评价（4）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [沃尔玛商品搜索](https://feedmcp.com/zh/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜沃尔玛美国站商品：标题、价格、原价、评分、评价数、是否有货、卖家、类目和主图，每页 20–40 个 | $0.006 |
| [沃尔玛商品详情](https://feedmcp.com/zh/apis/walmart/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个沃尔玛美国站商品的标题、价格、原价、品牌、评分、评价数、是否有货、描述和全部图片 | $0.003 |
| [沃尔玛类目商品](https://feedmcp.com/zh/apis/walmart/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个沃尔玛美国站类目下的商品：标题、价格、原价、评分、评价数、是否有货、卖家和主图，可按销量、评分、新品或价格排序，每页约 40 个，最多 25 页 | $0.003 |
| [沃尔玛商品评价](https://feedmcp.com/zh/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个沃尔玛商品的买家评价：标题、内容、星级、日期、有用数，以及是否已验证购买，一次最多 40 条，没有下一页 | $0.006 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [沃尔玛 MCP 专属接入页](https://feedmcp.com/zh/mcp/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「在沃尔玛搜空气炸锅，把价格、评分和卖家列成表」
- 「看看这个沃尔玛商品的评价，归纳大家抱怨最多的 5 个问题（贴上商品链接）」
- 「同一款空气炸锅，沃尔玛和亚马逊各卖多少钱」
- 「列出沃尔玛这个类目里最畅销的 40 个商品（贴上类目链接）」

## 常见问题

### 沃尔玛接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要沃尔玛账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

商品 ID 是商品链接 /ip/ 后面的数字；类目是类目链接末尾的数字，例如 3944_1089430_37807；也可以直接传链接。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读沃尔玛？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个沃尔玛商品的评价」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/walmart/](https://feedmcp.com/zh/apis/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
