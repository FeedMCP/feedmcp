---
title: "1688 数据 API（2026 第三方）：关键词找货源、找工厂、以图搜货与批发价 | FeedMCP"
description: "不需要 1688 账号的第三方数据 API：按关键词找货源，可按销量、价格排序，按价格区间和城市筛选（$0.01）；商品详情带批发价、规格库存和起订量（$0.01）；买家评价可只看差评或有图的（$0.025）；传一张图片找同款（$0.025）；按产品词找工厂，带厂房面积、员工人数和履约率（$0.025）；工厂在卖的商品带阶梯价和近一年销量（$0.0079）；还能查店铺、店铺全部商品和工厂档案。失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/alibaba1688/"
---
[数据接口](../apis.md) / 1688


# 1688数据 API

通过统一第三方 REST API 和远程 MCP 调用 9 个1688公开数据接口，覆盖商品、评价、店铺和搜索，每次 **$0.006 起**，纯按次付费（无月费）、**失败不收费**。不需要1688账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 9 个接口

### 商品和评价（6）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [1688 商品搜索](https://feedmcp.com/zh/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜 1688 的批发货源：标题、起批价、起订量、销量、复购率、供应商和主图，可按价格区间和城市筛选，每页 20 个，可往后翻页 | $0.01 |
| [1688 商品详情](https://feedmcp.com/zh/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个 1688 商品的标题、价格区间、起订量、库存、销量、各规格的价格和库存、商品参数、图片、发货地、运费和供应商 | $0.01 |
| [1688 商品评价](https://feedmcp.com/zh/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个 1688 商品的买家评价：内容、星级、时间、买的规格和件数、晒图，可只看好评、中评、差评、有图或有文字的，每页最多 20 条 | $0.025 |
| [1688 以图搜货](https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 传一张商品图片的链接，在 1688 找最像的 5 个货源：标题、价格、起订量、成交数、供应商和主图 | $0.025 |
| [1688 店铺的商品](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一家 1688 店铺在卖的商品：标题、价格、原价、起订量、销量、上架时间和主图，可按销量、价格或上新排序，每页 40 个，最多 10 页 | $0.025 |
| [1688 工厂的商品](https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一家 1688 工厂在卖的商品：标题、价格、按数量的阶梯价、起订量、近一年销量、上架时间、特点标签和主图，每页 20 个，最多 10 页 | $0.0079 |

### 店铺和工厂（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [1688 店铺资料](https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一家 1688 店铺的名称、服务评分、粉丝数、开店年数、实力商家和超级工厂标识、买家印象标签和基本信息，传店里任意一个商品的链接也能查 | $0.006 |
| [1688 工厂搜索](https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按产品词找 1688 的源头工厂：店名、所在地、主营产品、厂房面积、员工人数、开店年数、回头率、响应率、履约率、验厂和认证、榜单名次，以及几个代表商品，每页约 20 家，可往后翻页 | $0.025 |
| [1688 工厂档案](https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一家 1688 工厂的地址、成立时间、员工人数、厂房面积、产线和设备、年交易额、加工方式、起订量、认证和验厂、回头率、响应率、履约率、榜单名次和工商登记 | $0.006 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [1688 MCP 专属接入页](https://feedmcp.com/zh/mcp/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「在 1688 找保温杯货源，按销量排序，列出价格、起订量和供应商」
- 「用这张商品图在 1688 找同款，按价格从低到高排（贴上图片链接）」
- 「看看这个 1688 商品每个规格的批发价和库存（贴上商品链接）」
- 「这个 1688 商品的中评和差评在说什么（贴上商品链接）」
- 「在 1688 找做露营推车的工厂，列出所在地、厂房面积、员工人数和履约率」
- 「这家 1688 工厂在卖什么，列出阶梯价和近一年销量」

## 常见问题

### 1688接口多少钱？

每次 $0.006 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要1688账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

商品 ID 是商品链接 /offer/ 后面的数字；也可以直接传商品链接。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读1688？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个1688商品的评价」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/alibaba1688/](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
