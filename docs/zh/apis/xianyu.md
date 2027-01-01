---
title: "闲鱼数据 API（2026 第三方）：二手商品搜索、价格行情、成色和想要人数 | FeedMCP"
description: "不需要闲鱼账号的第三方数据 API：按关键词搜二手商品，可按最新发布或价格排序、按价格区间筛选（每页 20 条，$0.025）；商品详情带描述、成色、是否卖出、想要和浏览人数、卖家成交件数（$0.025）；一个卖家在售的全部商品（$0.003）和闲鱼热搜词（$0.003）。失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/xianyu/"
---
[数据接口](../apis.md) / 闲鱼


# 闲鱼数据 API

通过统一第三方 REST API 和远程 MCP 调用 4 个闲鱼公开数据接口，覆盖商品、搜索和热榜，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要闲鱼账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 4 个接口

### 商品（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [闲鱼商品搜索](https://feedmcp.com/zh/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜闲鱼的二手商品：标题、价格、所在地、想要人数、标签、发布时间、卖家昵称和主图，可按最新或价格排序、按价格区间筛选，每页 20 个，可往后翻页 | $0.025 |
| [闲鱼商品详情](https://feedmcp.com/zh/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个闲鱼商品的标题、描述、价格、成色、是否已卖出、想要、浏览和收藏人数、所在地、运费、发布时间、图片、参数，以及卖家在售和已卖出的件数 | $0.025 |
| [闲鱼卖家在售商品](https://feedmcp.com/zh/apis/xianyu/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个闲鱼卖家正在卖的商品：标题、价格、想要人数、是否包邮、成色等标签和主图，还有在售总件数，每页 10 个，最多 20 页 | $0.003 |

### 热榜（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [闲鱼热搜词](https://feedmcp.com/zh/apis/xianyu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 闲鱼搜索页此刻的热搜词，约 10 个，带名次，可以直接拿去搜商品 | $0.003 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [闲鱼 MCP 专属接入页](https://feedmcp.com/zh/mcp/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「闲鱼上二手 iPhone 15 Pro 256G 现在什么价，给我中位数和区间」
- 「在闲鱼找 500 到 3000 元的二手相机，按最新发布排」
- 「看看这个闲鱼商品的成色、想要人数和卖家卖出过多少件（贴上商品链接）」
- 「这个闲鱼卖家还在卖什么，按价格排个表（贴上他的一个商品）」
- 「闲鱼现在的热搜词是什么，每个词的二手价大概多少」

## 常见问题

### 闲鱼接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要闲鱼账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

商品 ID 是商品链接 goofish.com/item?id= 后面的数字；也可以直接传商品链接。卖家 ID 是商品结果里的 shop.id。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读闲鱼？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个闲鱼商品的价格和规格」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/xianyu/](https://feedmcp.com/zh/apis/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
