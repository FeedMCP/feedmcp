---
title: "淘宝数据 API（2026 第三方）：关键词搜商品，查淘宝天猫价格、规格库存和图片 | FeedMCP"
description: "不需要淘宝账号或开放平台资质的第三方数据 API：按关键词搜淘宝和天猫商品，带券后价、划线价、店铺和发货地（每页约 20 条，$0.0209）；传商品 ID、淘宝或天猫链接，也可以传 e.tb.cn 分享链接，查标题、页面价、每个规格的价格和库存、主图、详情图和店铺名（$0.007）。失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/taobao/"
---
[数据接口](../apis.md) / 淘宝


# 淘宝数据 API

通过统一第三方 REST API 和远程 MCP 调用 2 个淘宝公开数据接口，覆盖商品和搜索，每次 **$0.007 起**，纯按次付费（无月费）、**失败不收费**。不需要淘宝账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 2 个接口

### 商品（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [淘宝商品搜索](https://feedmcp.com/zh/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜淘宝和天猫商品：标题、券后价、划线价、店铺、发货地、是不是天猫、是否包邮和主图，每页约 20 个，最多 50 页。价格多是推广渠道的券后价，常比商品页低；要页面价，拿 id 查淘宝商品详情 | $0.0209 |
| [淘宝商品详情](https://feedmcp.com/zh/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个淘宝或天猫商品的标题、页面价、各规格的价格和库存、主图和详情图、店铺名，页面上有时还有原价、券后价、销量、品牌、参数和发货地 | $0.007 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [淘宝 MCP 专属接入页](https://feedmcp.com/zh/mcp/taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「在淘宝搜蓝牙耳机，列出券后价、店铺和发货地，再查前 3 个的商品页价格」
- 「看看这个淘宝商品现在多少钱，各个规格还有多少货（贴上商品链接）」
- 「把这个天猫商品的主图和详情图链接都列出来（贴上商品链接）」
- 「同一款保温杯，淘宝和京东各卖多少钱（贴上两个商品链接）」

## 常见问题

### 淘宝接口多少钱？

每次 $0.007 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要淘宝账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

商品 ID 是淘宝或天猫商品链接里 id= 后面的数字；也可以直接传商品链接或 e.tb.cn 分享链接。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读淘宝？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个淘宝商品的价格和规格」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/taobao/](https://feedmcp.com/zh/apis/taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
