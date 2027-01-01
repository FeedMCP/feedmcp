---
title: "亚马逊数据 API（2026 第三方）：商品搜索、历史价格、各卖家报价、评价与畅销榜 | FeedMCP"
description: "不需要亚马逊账号或 PA-API 资格的第三方亚马逊 API：按关键词搜商品（$0.01），按 ASIN 查价格、评分、库存、类目排名和卖点，读商品页上的评价，拉类目畅销榜，支持美、英、德、日等 11 个国家站，每次 $0.006；商品的历史价格和历史最低价（$0.025）；美国站商品的默认卖家还剩多少件（$0.0087）；还能翻看美国站整个类目的商品（$0.03）、一个卖家的全部商品（$0.003），查一个商品有哪些卖家在卖、各卖多少钱（$0.025）。失败不收费。"
canonical: "https://feedmcp.com/zh/apis/amazon/"
---
[数据接口](../apis.md) / 亚马逊


# 亚马逊数据 API

通过统一第三方 REST API 和远程 MCP 调用 9 个亚马逊公开数据接口，覆盖商品、评价和搜索，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要亚马逊账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 9 个接口

### 商品和评价（9）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [亚马逊商品搜索](https://feedmcp.com/zh/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜亚马逊商品：标题、价格、原价、评分、评价数和主图，支持 11 个国家站，每页 10 个，可往后翻页 | $0.01 |
| [亚马逊商品详情](https://feedmcp.com/zh/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个亚马逊商品的标题、品牌、价格、原价、评分、评价数、是否有货、类目、畅销榜排名、卖点、图片和卖家 | $0.006 |
| [亚马逊商品历史价格](https://feedmcp.com/zh/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个亚马逊商品过去的价格走势：一天一行，分购物车价、亚马逊自营价、第三方新品最低价和 FBA 新品最低价，附有记录以来的最低价、最高价和出现日期，以及当前价格、评分和是否有货，最多能看 10 年 | $0.025 |
| [亚马逊各卖家报价](https://feedmcp.com/zh/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个亚马逊美国站商品有哪些卖家在卖：每个卖家的价格、成色、发货方、配送说明、店铺评分和好评率，以及哪个是默认下单的卖家（Buy Box），一次约 10 条 | $0.025 |
| [亚马逊商品库存](https://feedmcp.com/zh/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个亚马逊美国站商品的默认卖家现在还剩多少件：能数清时给确切件数，卖家限购或不少于 999 件时给下限，还有每人限购几件。不含标题和价格 | $0.0087 |
| [亚马逊卖家的商品](https://feedmcp.com/zh/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个亚马逊美国站卖家在卖的商品：标题、价格、划线价、评分、近一个月销量、促销标签和主图，每页约 16 个，可往后翻页 | $0.003 |
| [亚马逊商品评价](https://feedmcp.com/zh/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个亚马逊商品页上展示的买家评价：标题、内容、星级、时间、有用数，以及是否已验证购买，通常十条左右 | $0.006 |
| [亚马逊畅销榜](https://feedmcp.com/zh/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个类目的亚马逊畅销榜：名次、商品、价格、评分、评价数和主图，每页 20 个，可往后翻页 | $0.006 |
| [亚马逊类目商品](https://feedmcp.com/zh/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个亚马逊美国站类目下的商品：标题、价格、评分、评价数、近一个月销量、是不是广告位、类目排名和主图，每页 24 个，可往后翻页 | $0.03 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [亚马逊 MCP 专属接入页](https://feedmcp.com/zh/mcp/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「在亚马逊搜水杯，把价格、评分和评价数列成表」
- 「看看这个亚马逊商品的价格、评分、类目排名和卖点（贴上商品链接）」
- 「这个亚马逊商品半年来的价格走势，现在是不是历史低价（贴上商品链接）」
- 「这个亚马逊商品有哪些卖家在跟卖，各卖多少钱（贴上商品链接）」
- 「拉一下亚马逊美国站 kitchen 类目的畅销榜，列出前 20 名的价格和评分」
- 「对比这 3 个 ASIN 的价格、评分和评价里的抱怨」
- 「这个亚马逊商品现在还剩多少件库存（贴上商品链接）」

## 常见问题

### 亚马逊接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要亚马逊账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

商品 ID 是 ASIN：商品链接 /dp/ 后面的 10 位字母数字；也可以直接传商品链接，国家站以链接为准。卖家 ID 以 A 开头，在链接的 seller= 或 me= 后面。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读亚马逊？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个亚马逊商品的评价」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/amazon/](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
