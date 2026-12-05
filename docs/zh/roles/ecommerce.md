---
title: "社交电商商品与买家评价 API（TikTok Shop & 小红书商城）（4 个接口，$0.004 起） | FeedMCP"
description: "查询 TikTok Shop 与小红书店铺的商品搜索、商品详情、销量价格以及买家真实图文评价列表。"
canonical: "https://feedmcp.com/zh/roles/ecommerce/"
---
[数据接口](../apis.md) / [按数据类型](../roles.md)


# 社交电商商品与买家评价 API（TikTok Shop & 小红书商城）

选品和竞品拆解离不开真实买家评价。FeedMCP 将 TikTok Shop 和小红书店铺的商品与评价统一为标准 `product` 与 `comment` 对象，支持按关键词搜商品、查店铺在售清单及翻页导出买家差评与晒图。

## 全部 4 个接口与价格

| 平台 | 接口 | ID | 每次价格 |
| --- | --- | --- | --- |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 商品搜索](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.products.search` | $0.004 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 商品详情](https://feedmcp.com/zh/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.products.get` | $0.004 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 商品评价](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.products.reviews.list` | $0.004 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 店铺的商品](https://feedmcp.com/zh/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.sellers.products.list` | $0.004 |

## 在 AI（MCP）里直接这样说

将 FeedMCP 的 [远程 MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)（`https://api.feedmcp.com/mcp`）添加到 Claude Code、Cursor、WorkBuddy 或 DeepSeek 后，可以直接说：

> 搜一下 TikTok Shop 和小红书店铺里的便携咖啡机商品，拉取销量最高那款的买家评价并整理高频差评点

## 常见问题

### 社交电商商品与买家评价 API（TikTok Shop & 小红书商城）覆盖哪些平台？多少钱一次？

共包含 **4 个跨平台统一接口**，单次调用 **$0.004 起**，按次付费、无月费，失败或超时不扣费。新用户注册即送 $0.10 免费试用额度。

### 不同平台返回的字段格式一样吗？

一样。FeedMCP 已把不同平台的原始数据清洗为统一的 [标准返回对象](https://feedmcp.com/zh/docs/objects/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)，你的代码或 AI Agent 无需为每个平台单独写解析器。

## 其他数据类型

- [跨平台社媒评论与楼中楼回复提取 API](https://feedmcp.com/zh/roles/comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [短视频与长视频字幕/逐字稿提取 API](https://feedmcp.com/zh/roles/transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [全网实时热搜榜与关键词趋势指数 API](https://feedmcp.com/zh/roles/trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [跨平台竞品广告库检索 API（Meta / Google / TikTok / LinkedIn）](https://feedmcp.com/zh/roles/ads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [达人营销与博主报价 API（抖音星图 & 小红书蒲公英）](https://feedmcp.com/zh/roles/creators/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [多平台社媒关键词搜索与品牌提及监测 API](https://feedmcp.com/zh/roles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)

---

网页版: https://feedmcp.com/zh/roles/ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles

---

> 在线文档：[https://feedmcp.com/zh/roles/ecommerce/](https://feedmcp.com/zh/roles/ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
