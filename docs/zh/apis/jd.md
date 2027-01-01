---
title: "京东数据 API（2026 第三方）：商品搜索、价格详情、规格、店铺商品与差评采集 | FeedMCP"
description: "不需要京东账号的第三方京东数据 API：按关键词搜商品（每页 20 条，$0.03），带价格、店铺、评价数和好评率；按商品 ID 查价格、是否有货、是不是自营（$0.01）；一次列出每个规格的价格、库存和限购（每个规格 $0.0038）；商品评价可只看差评、按最新排序，带追评和晒图（$0.025）；一家店铺在卖的全部商品（$0.0079）。失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/jd/"
---
[数据接口](../apis.md) / 京东


# 京东数据 API

通过统一第三方 REST API 和远程 MCP 调用 6 个京东公开数据接口，覆盖商品、评价和搜索，每次 **$0.0038 起**，纯按次付费（无月费）、**失败不收费**。不需要京东账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 6 个接口

### 商品和评价（6）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [京东商品搜索](https://feedmcp.com/zh/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜京东商品：标题、价格、评价数、好评率、店铺、是否自营、促销和主图，每页 20 个，可往后翻页 | $0.03 |
| [京东商品详情](https://feedmcp.com/zh/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个京东商品的标题、价格、品牌、是否有货、店铺、是不是京东自营、各规格的商品 ID 和图片、型号条码等参数，多数还带评价数、好评率和服务保障 | $0.01 |
| [京东商品各规格价格和库存](https://feedmcp.com/zh/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个京东商品的每个规格（SKU）各一条：规格名、价格、秒杀或补贴价、有没有货、库存、限购、配送时效、图片和店铺。按返回的规格数计费 | $0.0038/条（每次 $0.0038–0.076） |
| [京东商品评价](https://feedmcp.com/zh/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个京东商品的买家评价：内容、星级、时间、买的规格、图片、视频和追评，可只看好评、差评、有图或有追评的，每页约 10 条，可往后翻页 | $0.025 |
| [京东店铺的商品](https://feedmcp.com/zh/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一家京东店铺在卖的全部商品：标题、链接、主图、店铺名和是不是自营，新上架的在前，每页约 20 个，可往后翻页。不含价格，要价格请拿 id 查京东商品详情 | $0.0079 |
| [京东商品详情图](https://feedmcp.com/zh/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个京东商品详情页里的全部长图，按页面顺序给出图片链接，一次给全 | $0.025 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [京东 MCP 专属接入页](https://feedmcp.com/zh/mcp/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「在京东搜保温杯，把前 20 个商品的价格、店铺、评价数和好评率列成表」
- 「看看这个京东商品的价格、是否有货和有哪些规格（贴上商品链接）」
- 「看看这个京东商品的差评，归纳大家抱怨最多的 5 个问题（贴上商品链接）」
- 「这个京东商品最近的评价里，哪些人写了追评，追评说了什么」
- 「把这个京东商品每个规格的价格和有没有货列成表（贴上商品链接）」
- 「列出这家京东店铺最近上架的商品（贴上店铺链接）」

## 常见问题

### 京东接口多少钱？

每次 $0.0038 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要京东账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

商品 ID 是商品链接 item.jd.com/ 后面的数字；也可以直接传商品链接。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读京东？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个京东商品的评价」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/jd/](https://feedmcp.com/zh/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
