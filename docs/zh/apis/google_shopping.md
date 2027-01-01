---
title: "Google 购物 API（2026 第三方）：商品搜索、各店报价、评价和历史价格 | FeedMCP"
description: "第三方 Google 购物 API，每次 $0.003：一个关键词同时比较多个商家的价格，带划线价、评分、评价数、配送说明和优惠标签，支持 42 个国家和地区，可按价格区间筛选，每页 20–40 个；同一个商品可以接着查各店报价、买家评价和近一年的历史价格（每次 $0.003）。失败和没搜到都不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/google_shopping/"
---
[数据接口](../apis.md) / Google 购物


# Google 购物数据 API

通过统一第三方 REST API 和远程 MCP 调用 4 个 Google 购物公开数据接口，覆盖商品、评价和搜索，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要 Google 购物账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 4 个接口

### 商品和评价（4）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Google 购物搜索](https://feedmcp.com/zh/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜 Google 购物，一次比较多个商家的价格：标题、价格、划线价、商家、评分、评价数、配送说明、优惠标签和主图，支持 42 个国家和地区，可按价格区间筛选，每页 20–40 个 | $0.003 |
| [Google 购物各店报价](https://feedmcp.com/zh/apis/google_shopping/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 同一个商品在 Google 购物上有哪些商家在卖：每家的价格、是否有货、是不是二手、运费、退货说明和商家链接，第一页约 13 家，之后每页约 10 家，支持 42 个国家和地区 | $0.003 |
| [Google 购物商品评价](https://feedmcp.com/zh/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个 Google 购物商品的买家评价，Google 把各家网站的评价合在一起：标题、内容、星级、大概日期、评价者和来自哪个网站，可按星级筛选、按最新排序，每页 20 条 | $0.003 |
| [Google 购物历史价格](https://feedmcp.com/zh/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个 Google 购物商品近一年在各家店的价格走势：每家店的最新价、最低价、最高价和出现日期，以及每次变价的日期和价格，一般 3–5 家店，支持 42 个国家和地区 | $0.003 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Google 购物 MCP 专属接入页](https://feedmcp.com/zh/mcp/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「在 Google 购物搜 wireless earbuds，把商家、价格和评分列成表」
- 「同一款耳机，美国、英国和德国的 Google 购物各卖多少钱」
- 「搜 100–200 美元的空气炸锅，看看哪些商家在打折」
- 「这款耳机现在哪家最便宜，近一年最低卖过多少钱」
- 「看看这个商品的一星评价，归纳大家抱怨最多的 5 个问题」

## 常见问题

### Google 购物接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 Google 购物账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

搜索用关键词，用 country 选国家；查各店报价、评价和历史价格用搜索结果里的 id，选 multi_store 是 true 的。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 Google 购物？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个 Google 购物商品的评价」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/google_shopping/](https://feedmcp.com/zh/apis/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
