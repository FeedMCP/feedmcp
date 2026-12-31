---
title: "电商商品与买家评价 API（京东、1688、拼多多、闲鱼、亚马逊、eBay、TikTok Shop 等）（41 个接口，$0.003 起） | FeedMCP"
description: "京东、1688、拼多多、闲鱼、亚马逊、eBay、Etsy、Temu、速卖通、沃尔玛、阿里国际站、TikTok Shop、Facebook Marketplace、抖音和小红书商城的商品搜索、详情、价格、销量和买家评价，1688 可以以图搜货、查工厂，eBay 可以查成交价。"
canonical: "https://feedmcp.com/zh/roles/ecommerce/"
---
[数据接口](../apis.md) / [按数据类型](../roles.md)


# 电商商品与买家评价 API（京东、1688、拼多多、闲鱼、亚马逊、eBay、TikTok Shop 等）

选品和竞品拆解离不开真实买家评价。FeedMCP 把京东、1688、拼多多、闲鱼、亚马逊、eBay、Etsy、Temu、速卖通、沃尔玛、阿里国际站、TikTok Shop、Facebook Marketplace、抖音和小红书商城的商品与评价统一成 `product` 和 `comment` 对象：按关键词搜商品、用图片找货源、看价格和规格库存、查二手行情和成交价，再翻页读买家差评和晒图。各平台能查什么不一样，以下表为准。

## 全部 41 个接口与价格

| 平台 | 接口 | ID | 每次价格 |
| --- | --- | --- | --- |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 商品搜索](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.products.search` | $0.006 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 商品详情](https://feedmcp.com/zh/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.products.get` | $0.006 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 商品评价](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.products.reviews.list` | $0.006 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 店铺的商品](https://feedmcp.com/zh/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.sellers.products.list` | $0.006 |
| [小红书](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [小红书商品搜索](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xiaohongshu.shop.products.search` | $0.025 |
| [小红书](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [小红书商品详情](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xiaohongshu.shop.products.get` | $0.025 |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [抖音商品详情](https://feedmcp.com/zh/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.shop.products.get` | $0.025 |
| [京东](https://feedmcp.com/zh/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [京东商品搜索](https://feedmcp.com/zh/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `jd.products.search` | $0.03 |
| [京东](https://feedmcp.com/zh/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [京东商品评价](https://feedmcp.com/zh/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `jd.products.reviews.list` | $0.025 |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 商品搜索](https://feedmcp.com/zh/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.products.search` | $0.01 |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 商品详情](https://feedmcp.com/zh/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.products.get` | $0.01 |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 以图搜货](https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.products.image.search` | $0.025 |
| [亚马逊](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [亚马逊商品搜索](https://feedmcp.com/zh/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `amazon.products.search` | $0.01 |
| [亚马逊](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [亚马逊商品详情](https://feedmcp.com/zh/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `amazon.products.get` | $0.006 |
| [亚马逊](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [亚马逊商品评价](https://feedmcp.com/zh/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `amazon.products.reviews.list` | $0.006 |
| [亚马逊](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [亚马逊畅销榜](https://feedmcp.com/zh/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `amazon.bestsellers.list` | $0.006 |
| [亚马逊](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [亚马逊类目商品](https://feedmcp.com/zh/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `amazon.categories.products.list` | $0.03 |
| [京东](https://feedmcp.com/zh/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [京东商品详情图](https://feedmcp.com/zh/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `jd.products.images.get` | $0.025 |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 店铺资料](https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.shops.get` | $0.006 |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 店铺的商品](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.shops.products.list` | $0.025 |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 工厂档案](https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.factories.get` | $0.006 |
| [拼多多](https://feedmcp.com/zh/apis/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [拼多多商品搜索](https://feedmcp.com/zh/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `pinduoduo.products.search` | $0.025 |
| [拼多多](https://feedmcp.com/zh/apis/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [拼多多店铺的商品](https://feedmcp.com/zh/apis/pinduoduo/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `pinduoduo.shops.products.list` | $0.025 |
| [闲鱼](https://feedmcp.com/zh/apis/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [闲鱼商品搜索](https://feedmcp.com/zh/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xianyu.products.search` | $0.025 |
| [闲鱼](https://feedmcp.com/zh/apis/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [闲鱼商品详情](https://feedmcp.com/zh/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xianyu.products.get` | $0.025 |
| [eBay](https://feedmcp.com/zh/apis/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [eBay 商品搜索](https://feedmcp.com/zh/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `ebay.products.search` | $0.006 |
| [eBay](https://feedmcp.com/zh/apis/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [eBay 已成交商品](https://feedmcp.com/zh/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `ebay.products.sold.search` | $0.006 |
| [eBay](https://feedmcp.com/zh/apis/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [eBay 商品详情](https://feedmcp.com/zh/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `ebay.products.get` | $0.003 |
| [Etsy](https://feedmcp.com/zh/apis/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Etsy 商品搜索](https://feedmcp.com/zh/apis/etsy/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `etsy.products.search` | $0.006 |
| [Etsy](https://feedmcp.com/zh/apis/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Etsy 商品详情](https://feedmcp.com/zh/apis/etsy/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `etsy.products.get` | $0.006 |
| [Temu](https://feedmcp.com/zh/apis/temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Temu 商品搜索](https://feedmcp.com/zh/apis/temu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `temu.products.search` | $0.006 |
| [Temu](https://feedmcp.com/zh/apis/temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Temu 商品详情](https://feedmcp.com/zh/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `temu.products.get` | $0.01 |
| [Facebook](https://feedmcp.com/zh/apis/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Facebook Marketplace 搜索](https://feedmcp.com/zh/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `facebook.marketplace.products.search` | $0.006 |
| [Facebook](https://feedmcp.com/zh/apis/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Facebook Marketplace 商品详情](https://feedmcp.com/zh/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `facebook.marketplace.products.get` | $0.003 |
| [速卖通](https://feedmcp.com/zh/apis/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [速卖通商品搜索](https://feedmcp.com/zh/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `aliexpress.products.search` | $0.006 |
| [速卖通](https://feedmcp.com/zh/apis/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [速卖通商品详情](https://feedmcp.com/zh/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `aliexpress.products.get` | $0.006 |
| [速卖通](https://feedmcp.com/zh/apis/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [速卖通商品评价](https://feedmcp.com/zh/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `aliexpress.products.reviews.list` | $0.006 |
| [沃尔玛](https://feedmcp.com/zh/apis/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [沃尔玛商品搜索](https://feedmcp.com/zh/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `walmart.products.search` | $0.006 |
| [沃尔玛](https://feedmcp.com/zh/apis/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [沃尔玛商品评价](https://feedmcp.com/zh/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `walmart.products.reviews.list` | $0.006 |
| [阿里国际站](https://feedmcp.com/zh/apis/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [阿里国际站商品搜索](https://feedmcp.com/zh/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba.products.search` | $0.006 |
| [阿里国际站](https://feedmcp.com/zh/apis/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [阿里国际站商品详情](https://feedmcp.com/zh/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba.products.get` | $0.003 |

## 在 AI（MCP）里直接这样说

将 FeedMCP 的 [远程 MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)（`https://api.feedmcp.com/mcp`）添加到 Claude Code、Cursor、WorkBuddy 或 DeepSeek 后，可以直接说：

> 在京东搜便携咖啡机，读评价数最多那款的差评，整理出现最多的问题，再到 1688 找类似货源的批发价

## 常见问题

### 电商商品与买家评价 API（京东、1688、拼多多、闲鱼、亚马逊、eBay、TikTok Shop 等）覆盖哪些平台？多少钱一次？

共包含 **41 个跨平台统一接口**，单次调用 **$0.003 起**，按次付费、无月费，失败或超时不扣费。新用户注册即送 $0.10 免费试用额度。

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
