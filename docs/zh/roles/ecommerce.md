---
title: "电商商品与买家评价 API（京东、1688、拼多多、闲鱼、亚马逊、eBay、TikTok Shop 等）（77 个接口，$0.003 起） | FeedMCP"
description: "京东、淘宝、1688、拼多多、闲鱼、得物、亚马逊、eBay、Etsy、Temu、Shopee、速卖通、沃尔玛、阿里国际站、Google 购物、Shopify、TikTok Shop、Facebook Marketplace、抖音和小红书商城的商品搜索、详情、价格、销量和买家评价，TikTok Shop 和快手可以看热销榜，1688 可以以图搜货、找工厂，eBay 可以查成交价，亚马逊和 Google 购物可以查历史价格和各家报价，亚马逊美国站还能查库存，拼多多可以查百亿补贴。"
canonical: "https://feedmcp.com/zh/roles/ecommerce/"
---
[数据接口](../apis.md) / [按数据类型](../roles.md)


# 电商商品与买家评价 API（京东、1688、拼多多、闲鱼、亚马逊、eBay、TikTok Shop 等）

选品和竞品拆解离不开真实买家评价。FeedMCP 把京东、淘宝、1688、拼多多、闲鱼、得物、亚马逊、eBay、Etsy、Temu、Shopee、速卖通、沃尔玛、阿里国际站、Google 购物、Shopify、TikTok Shop、Facebook Marketplace、抖音和小红书商城的商品与评价统一成 `product` 和 `comment` 对象：按关键词搜商品、用图片找货源、看价格和规格库存、查二手行情和成交价，再翻页读买家差评和晒图。各平台能查什么不一样，以下表为准。

## 全部 77 个接口与价格

| 平台 | 接口 | ID | 每次价格 |
| --- | --- | --- | --- |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 商品搜索](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.products.search` | $0.006 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 商品详情](https://feedmcp.com/zh/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.products.get` | $0.006 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 商品评价](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.products.reviews.list` | $0.006 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 店铺的商品](https://feedmcp.com/zh/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.sellers.products.list` | $0.006 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 热销榜](https://feedmcp.com/zh/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.bestsellers.list` | $0.003 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 类目商品](https://feedmcp.com/zh/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.categories.products.list` | $0.003 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 类目表](https://feedmcp.com/zh/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.categories.list` | $0.003 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok Shop 带货达人](https://feedmcp.com/zh/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.shop.creators.get` | $0.003 |
| [快手](https://feedmcp.com/zh/apis/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [快手带货榜](https://feedmcp.com/zh/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `kuaishou.shop.bestsellers.list` | $0.003 |
| [小红书](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [小红书商品搜索](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xiaohongshu.shop.products.search` | $0.025 |
| [小红书](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [小红书商品详情](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xiaohongshu.shop.products.get` | $0.025 |
| [小红书](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [小红书商品评价](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xiaohongshu.shop.products.reviews.list` | $0.0086 |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [抖音商品详情](https://feedmcp.com/zh/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.shop.products.get` | $0.025 |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [抖音商品搜索](https://feedmcp.com/zh/apis/douyin/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.shop.products.search` | $0.0124 |
| [京东](https://feedmcp.com/zh/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [京东商品搜索](https://feedmcp.com/zh/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `jd.products.search` | $0.03 |
| [京东](https://feedmcp.com/zh/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [京东商品详情](https://feedmcp.com/zh/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `jd.products.get` | $0.01 |
| [京东](https://feedmcp.com/zh/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [京东商品各规格价格和库存](https://feedmcp.com/zh/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `jd.products.skus.list` | $0.0038/条（每次 $0.0038–0.076） |
| [京东](https://feedmcp.com/zh/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [京东商品评价](https://feedmcp.com/zh/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `jd.products.reviews.list` | $0.025 |
| [京东](https://feedmcp.com/zh/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [京东店铺的商品](https://feedmcp.com/zh/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `jd.shops.products.list` | $0.0079 |
| [淘宝](https://feedmcp.com/zh/apis/taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [淘宝商品搜索](https://feedmcp.com/zh/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `taobao.products.search` | $0.0209 |
| [淘宝](https://feedmcp.com/zh/apis/taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [淘宝商品详情](https://feedmcp.com/zh/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `taobao.products.get` | $0.007 |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 商品搜索](https://feedmcp.com/zh/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.products.search` | $0.01 |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 商品详情](https://feedmcp.com/zh/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.products.get` | $0.01 |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 商品评价](https://feedmcp.com/zh/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.products.reviews.list` | $0.025 |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 以图搜货](https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.products.image.search` | $0.025 |
| [亚马逊](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [亚马逊商品搜索](https://feedmcp.com/zh/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `amazon.products.search` | $0.01 |
| [亚马逊](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [亚马逊商品详情](https://feedmcp.com/zh/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `amazon.products.get` | $0.006 |
| [亚马逊](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [亚马逊商品历史价格](https://feedmcp.com/zh/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `amazon.products.price_history.get` | $0.025 |
| [亚马逊](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [亚马逊各卖家报价](https://feedmcp.com/zh/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `amazon.products.offers.list` | $0.025 |
| [亚马逊](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [亚马逊商品库存](https://feedmcp.com/zh/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `amazon.products.stock.get` | $0.0087 |
| [亚马逊](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [亚马逊卖家的商品](https://feedmcp.com/zh/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `amazon.sellers.products.list` | $0.003 |
| [亚马逊](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [亚马逊商品评价](https://feedmcp.com/zh/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `amazon.products.reviews.list` | $0.006 |
| [亚马逊](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [亚马逊畅销榜](https://feedmcp.com/zh/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `amazon.bestsellers.list` | $0.006 |
| [亚马逊](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [亚马逊类目商品](https://feedmcp.com/zh/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `amazon.categories.products.list` | $0.03 |
| [京东](https://feedmcp.com/zh/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [京东商品详情图](https://feedmcp.com/zh/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `jd.products.images.get` | $0.025 |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 店铺资料](https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.shops.get` | $0.006 |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 店铺的商品](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.shops.products.list` | $0.025 |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 工厂搜索](https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.factories.search` | $0.025 |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 工厂的商品](https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.factories.products.list` | $0.0079 |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 工厂档案](https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.factories.get` | $0.006 |
| [拼多多](https://feedmcp.com/zh/apis/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [拼多多商品搜索](https://feedmcp.com/zh/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `pinduoduo.products.search` | $0.025 |
| [拼多多](https://feedmcp.com/zh/apis/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [拼多多百亿补贴查询](https://feedmcp.com/zh/apis/pinduoduo/products/subsidy/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `pinduoduo.products.subsidy.list` | $0.0093 |
| [拼多多](https://feedmcp.com/zh/apis/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [拼多多店铺的商品](https://feedmcp.com/zh/apis/pinduoduo/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `pinduoduo.shops.products.list` | $0.025 |
| [闲鱼](https://feedmcp.com/zh/apis/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [闲鱼商品搜索](https://feedmcp.com/zh/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xianyu.products.search` | $0.025 |
| [闲鱼](https://feedmcp.com/zh/apis/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [闲鱼商品详情](https://feedmcp.com/zh/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xianyu.products.get` | $0.025 |
| [闲鱼](https://feedmcp.com/zh/apis/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [闲鱼卖家在售商品](https://feedmcp.com/zh/apis/xianyu/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xianyu.sellers.products.list` | $0.003 |
| [闲鱼](https://feedmcp.com/zh/apis/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [闲鱼热搜词](https://feedmcp.com/zh/apis/xianyu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xianyu.trends.list` | $0.003 |
| [得物](https://feedmcp.com/zh/apis/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [得物商品搜索](https://feedmcp.com/zh/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `dewu.products.search` | $0.0159 |
| [得物](https://feedmcp.com/zh/apis/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [得物各尺码价格](https://feedmcp.com/zh/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `dewu.products.sizes.get` | $0.003 |
| [得物](https://feedmcp.com/zh/apis/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [得物商品价格](https://feedmcp.com/zh/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `dewu.products.get` | $0.025 |
| [eBay](https://feedmcp.com/zh/apis/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [eBay 商品搜索](https://feedmcp.com/zh/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `ebay.products.search` | $0.006 |
| [eBay](https://feedmcp.com/zh/apis/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [eBay 已成交商品](https://feedmcp.com/zh/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `ebay.products.sold.search` | $0.006 |
| [eBay](https://feedmcp.com/zh/apis/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [eBay 商品详情](https://feedmcp.com/zh/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `ebay.products.get` | $0.003 |
| [Etsy](https://feedmcp.com/zh/apis/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Etsy 商品搜索](https://feedmcp.com/zh/apis/etsy/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `etsy.products.search` | $0.006 |
| [Etsy](https://feedmcp.com/zh/apis/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Etsy 商品详情](https://feedmcp.com/zh/apis/etsy/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `etsy.products.get` | $0.006 |
| [Etsy](https://feedmcp.com/zh/apis/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Etsy 店铺商品](https://feedmcp.com/zh/apis/etsy/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `etsy.shops.products.list` | $0.003 |
| [Temu](https://feedmcp.com/zh/apis/temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Temu 商品搜索](https://feedmcp.com/zh/apis/temu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `temu.products.search` | $0.006 |
| [Temu](https://feedmcp.com/zh/apis/temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Temu 商品详情](https://feedmcp.com/zh/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `temu.products.get` | $0.01 |
| [Shopee](https://feedmcp.com/zh/apis/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Shopee 商品搜索](https://feedmcp.com/zh/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `shopee.products.search` | $0.0099 |
| [Shopee](https://feedmcp.com/zh/apis/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Shopee 商品资料和规格](https://feedmcp.com/zh/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `shopee.products.get` | $0.003 |
| [Shopee](https://feedmcp.com/zh/apis/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Shopee 商品评价](https://feedmcp.com/zh/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `shopee.products.reviews.list` | $0.0203 |
| [Facebook](https://feedmcp.com/zh/apis/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Facebook Marketplace 搜索](https://feedmcp.com/zh/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `facebook.marketplace.products.search` | $0.006 |
| [Facebook](https://feedmcp.com/zh/apis/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Facebook Marketplace 商品详情](https://feedmcp.com/zh/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `facebook.marketplace.products.get` | $0.003 |
| [速卖通](https://feedmcp.com/zh/apis/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [速卖通商品搜索](https://feedmcp.com/zh/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `aliexpress.products.search` | $0.006 |
| [速卖通](https://feedmcp.com/zh/apis/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [速卖通商品详情](https://feedmcp.com/zh/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `aliexpress.products.get` | $0.006 |
| [速卖通](https://feedmcp.com/zh/apis/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [速卖通商品评价](https://feedmcp.com/zh/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `aliexpress.products.reviews.list` | $0.006 |
| [沃尔玛](https://feedmcp.com/zh/apis/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [沃尔玛商品搜索](https://feedmcp.com/zh/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `walmart.products.search` | $0.006 |
| [沃尔玛](https://feedmcp.com/zh/apis/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [沃尔玛商品详情](https://feedmcp.com/zh/apis/walmart/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `walmart.products.get` | $0.003 |
| [沃尔玛](https://feedmcp.com/zh/apis/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [沃尔玛类目商品](https://feedmcp.com/zh/apis/walmart/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `walmart.categories.products.list` | $0.003 |
| [沃尔玛](https://feedmcp.com/zh/apis/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [沃尔玛商品评价](https://feedmcp.com/zh/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `walmart.products.reviews.list` | $0.006 |
| [阿里国际站](https://feedmcp.com/zh/apis/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [阿里国际站商品搜索](https://feedmcp.com/zh/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba.products.search` | $0.006 |
| [阿里国际站](https://feedmcp.com/zh/apis/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [阿里国际站商品详情](https://feedmcp.com/zh/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba.products.get` | $0.003 |
| [Google 购物](https://feedmcp.com/zh/apis/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Google 购物搜索](https://feedmcp.com/zh/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `google_shopping.products.search` | $0.003 |
| [Google 购物](https://feedmcp.com/zh/apis/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Google 购物各店报价](https://feedmcp.com/zh/apis/google_shopping/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `google_shopping.products.offers.list` | $0.003 |
| [Google 购物](https://feedmcp.com/zh/apis/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Google 购物商品评价](https://feedmcp.com/zh/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `google_shopping.products.reviews.list` | $0.003 |
| [Google 购物](https://feedmcp.com/zh/apis/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Google 购物历史价格](https://feedmcp.com/zh/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `google_shopping.products.price_history.get` | $0.003 |
| [Shopify](https://feedmcp.com/zh/apis/shopify/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Shopify 店铺商品](https://feedmcp.com/zh/apis/shopify/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `shopify.shops.products.list` | $0.003 |

## 在 AI（MCP）里直接这样说

将 FeedMCP 的 [远程 MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)（`https://api.feedmcp.com/mcp`）添加到 Claude Code、Cursor、WorkBuddy 或 DeepSeek 后，可以直接说：

> 在京东搜便携咖啡机，读评价数最多那款的差评，整理出现最多的问题，再到 1688 找类似货源的批发价

## 常见问题

### 电商商品与买家评价 API（京东、1688、拼多多、闲鱼、亚马逊、eBay、TikTok Shop 等）覆盖哪些平台？多少钱一次？

共包含 **77 个跨平台统一接口**，单次调用 **$0.003 起**，按次付费、无月费，失败或超时不扣费。新用户注册即送 $0.10 免费试用额度。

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
