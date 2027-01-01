---
title: "得物数据 API（2026 第三方）：商品搜索、价格、发售价、货号和各尺码价格 | FeedMCP"
description: "不需要得物账号的第三方数据 API：传商品编号或分享链接，查国内得物的人民币最低价和最高价、官方发售价、货号、品牌和全部尺码（$0.025）；按关键词或货号搜得物国际站（POIZON）的商品（每页 20 条，$0.0159），再查每个尺码的韩元价格和有没有货（$0.003）。失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/dewu/"
---
[数据接口](../apis.md) / 得物


# 得物数据 API

通过统一第三方 REST API 和远程 MCP 调用 3 个得物公开数据接口，覆盖商品和搜索，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要得物账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 3 个接口

### 商品（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [得物商品搜索](https://feedmcp.com/zh/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词或货号搜得物国际站（POIZON）的商品：英文标题、货号、品牌、类目、发售日期、最低价、销量和主图，每页 20 个，可往后翻页。价格是韩元；中文、英文关键词都行 | $0.0159 |
| [得物各尺码价格](https://feedmcp.com/zh/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一件得物国际站（POIZON）商品每个尺码的价格和有没有货，还有最高价、货号、品牌、发售日期、参数和图片。价格是韩元；返回的 spu_id 可以拿去查国内得物的人民币价 | $0.003 |
| [得物商品价格](https://feedmcp.com/zh/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一件得物商品的最低价和最高价、官方发售价、货号、品牌、类目、全部尺码和图片，价格是国内得物的人民币价；不含各尺码的单独价格和库存 | $0.025 |

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [得物 MCP 专属接入页](https://feedmcp.com/zh/mcp/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这双鞋在得物现在卖多少钱，比发售价高还是低（贴上商品链接）」
- 「这件得物商品的货号、品牌和全部尺码是什么」
- 「拿这双鞋的货号，比一比得物和闲鱼上的价格」
- 「在得物搜 adidas samba，按销量排，看看卖得最多的那双每个尺码多少钱」

## 常见问题

### 得物接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要得物账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

国内得物的商品编号（SPU）是商品链接 spuId= 后面的数字；也可以直接传商品链接或分享链接。商品搜索返回的是国际站编号，只能拿去查各尺码价格，那里会给出对应的 SPU。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读得物？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这个得物商品的价格和规格」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

---

网页版: https://feedmcp.com/zh/apis/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/dewu/](https://feedmcp.com/zh/apis/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
