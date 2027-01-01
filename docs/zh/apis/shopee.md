---
title: "Shopee 数据 API（2026 第三方）：东南亚各站商品搜索、规格和买家评价 | FeedMCP"
description: "不需要 Shopee 账号的第三方 API：按关键词搜新加坡、马来西亚、泰国、菲律宾、越南、印尼、台湾和巴西站的商品，可按价格筛选和排序（$0.0099）；商品描述、规格有没有货、参数和店铺资料（$0.003）；买家评价可只看某个星级，带晒图和卖家回复（$0.0203）。失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/shopee/"
---
[数据接口](../apis.md) / Shopee


# Shopee 数据 API

通过统一第三方 REST API 和远程 MCP 调用 3 个 Shopee 公开数据接口，覆盖商品、评价和搜索，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要 Shopee 账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 3 个接口

### 商品和评价（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Shopee 商品搜索](https://feedmcp.com/zh/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜 Shopee 商品：标题、价格、主图和发货地，支持新加坡、马来西亚、泰国、菲律宾、越南、印尼、台湾和巴西 8 个站，可按价格区间筛选和排序，一次给前 20 个。销量和评分多数站没有，巴西站有 | $0.0099 |
| [Shopee 商品资料和规格](https://feedmcp.com/zh/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个 Shopee 商品的标题、描述、品牌、类目、每个规格有没有货、参数、图片、视频和店铺资料（评分、粉丝数、商品数），支持 9 个国家站。不含价格和销量，要价格请用商品搜索 | $0.003 |
| [Shopee 商品评价](https://feedmcp.com/zh/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个 Shopee 商品的买家评价：星级、内容、日期、买的规格、图片、视频和卖家回复，每页约 20 条，可往后翻页。默认从五星往一星给，看差评请用 rating；不少买家只打星、没写字 | $0.0203 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [Shopee MCP 专属接入页](https://feedmcp.com/zh/mcp/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「在 Shopee 马来西亚站搜无线耳机，按价格从低到高排」
- 「看看这个 Shopee 商品有哪些规格、哪些有货（贴上商品链接）」
- 「看看这个 Shopee 商品的一星和二星评价，归纳买家在抱怨什么（贴上商品链接）」
- 「同一款水杯，Shopee 新加坡、泰国和越南站各卖多少钱」

## 常见问题

### Shopee 接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要 Shopee 账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

商品 ID 写成「店铺 ID.商品 ID」，例如 365724912.9329460325，就是搜索结果里的 id，要和 country 一起传；直接传商品链接更省事，国家站以链接为准。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读 Shopee？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个 Shopee 商品的评价」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/shopee/](https://feedmcp.com/zh/apis/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
