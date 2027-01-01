---
title: "TikTok Shop 类目商品 API：每次 $0.003 | FeedMCP"
description: "一个 TikTok Shop 类目下的商品：标题、价格、原价、销量、评分、评价数、店铺和主图，可选国家站，每页 10–20 个，可往后翻页。 成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/tiktok/shop/categories/products/list/"
---
[数据接口](../../../../../apis.md) / [TikTok](../../../../tiktok.md)


# TikTok Shop 类目商品 API

一个 TikTok Shop 类目下的商品：标题、价格、原价、销量、评分、评价数、店铺和主图，可选国家站，每页 10–20 个，可往后翻页。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/tiktok/shop/categories/products/list` |
| ID | `tiktok.shop.categories.products.list` |
| 价格 | **$0.003** / 次 |
| 返回 | 一页 商品对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 每页 10–20 个，有的国家站只有一页，以 `page.has_more` 为准。翻页时类目和国家要和第一页一样。类目里没有商品时返回空列表，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `category_id` | string | <span class="nw">二选一</span> | 类目编号，各国家站通用。一级类目：601450 美妆个护、700645 保健、601152 女装和内衣、824328 男装和内衣、601352 鞋靴、824584 箱包、605248 时尚配饰、953224 珠宝、802184 童装、602284 母婴、601303 穆斯林服饰、600001 家居日用、600024 厨房用品、600942 家用电器、600154 家纺布艺、604453 家具、604968 家装建材、604579 五金工具、601739 手机数码、601755 电脑办公、603014 运动户外、604206 玩具、951432 收藏品、602118 宠物用品、605196 汽车摩托车、700437 食品饮料、801928 图书音像、856720 二手。二级、三级类目的编号在类目链接末尾 |
| `url` | string | <span class="nw">二选一</span> | 类目链接（shop.tiktok.com/us/c/…/601450） |
| `country` | `US` / `MX` / `JP` / `ID` / `MY` / `PH` / `SG` / `TH` / `VN` | 否 | 哪个国家站，默认 US；价格用当地货币，链接里带国家（如 /mx/）时以链接为准，默认 `US` |
| `cursor` | string | 否 | 翻页游标。第一页不传；下一页传上一页返回的 page.next_cursor。每一页单独计费 |

## 返回字段

`data.items` 是一组「商品」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 商品 ID，可以直接传给商品详情和商品评价接口 |
| `platform` | string | 平台：tiktok、xiaohongshu、douyin、kuaishou、jd、taobao、alibaba1688、pinduoduo、xianyu、dewu、amazon、ebay、etsy、temu、shopee、aliexpress、walmart、alibaba、google_shopping、shopify、facebook |
| `url` | string \| null | 商品页链接 |
| `title` | string \| null | 商品标题 |
| `images` | string[] | 商品图片（列表里只有主图） |
| `price.amount` | number \| null | 售价 |
| `price.original` | number \| null | 原价（有折扣时才有） |
| `price.currency` | string \| null | 币种，例如 USD |
| `rating` | number \| null | 评分，满分 5 |
| `review_count` | number \| null | 评价数 |
| `sold_count` | number \| null | 销量 |
| `category` | string \| null | 最细一级的类目 |
| `shop.id` | string \| null | 店铺 ID；TikTok Shop、1688、拼多多、闲鱼和亚马逊的可以直接传给店铺的商品接口 |
| `shop.name` | string \| null | 店铺名 |
| `shop.rating` | number \| null | 店铺评分（商品详情、亚马逊和 Google 购物的报价、Etsy） |
| `shop.followers` | number \| null | 店铺粉丝数（只有商品详情） |
| `shop.sold_count` | number \| null | 店铺总销量（只有商品详情） |
| `country` | string \| null | 国家站，例如 US |
| `description` | string \| null | 商品描述（商品详情和 Shopify 店铺商品） |
| `variants[].options` | object | 规格，例如 {"Color": "Black"}（商品详情和 Shopify 店铺商品） |
| `variants[].price` | number \| null | 这个规格的售价；原价在 original，币种同 price.currency |
| `variants[].stock` | number \| null | 这个规格的库存 |
| `brand` | string \| null | 品牌 |
| `tags` | string[] | 促销、服务或商品标签 |

## 什么时候扣费

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=tiktok.shop.categories.products.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/tiktok/shop/categories/products/list?category_id=601450" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/tiktok/shop/categories/products/list",
    params={"category_id": "601450"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/tiktok/shop/categories/products/list?category_id=601450", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "tiktok.shop.categories.products.list",
  "params": {
    "category_id": "601450"
  },
  "max_price": "0.003"
}
```

## 返回示例

示例数据是虚构的，格式和真实返回一致。

```json
{
  "code": "ok",
  "request_id": "req_7Qm2kXb9TzLp",
  "data": {
    "items": [
      {
        "id": "1731249726634562171",
        "platform": "tiktok",
        "url": "https://shop.tiktok.com/us/pdp/x/1731249726634562171",
        "title": "Pop-up camping tent for 4 1",
        "rating": 4.7,
        "review_count": 136,
        "sold_count": 1843,
        "category": null,
        "shop": {
          "id": "7495128284160625473",
          "name": "Trail Outfitters"
        },
        "country": "US",
        "images": [
          "https://p16-oec-general-useast5.ttcdn-us.com/tent.jpg"
        ],
        "price": {
          "amount": 149.99,
          "original": 199.99,
          "currency": "USD"
        },
        "brand": null,
        "tags": []
      },
      {
        "id": "1731249726634562172",
        "platform": "tiktok",
        "url": "https://shop.tiktok.com/us/pdp/x/1731249726634562172",
        "title": "Pop-up camping tent for 4 2",
        "rating": 4.7,
        "review_count": 136,
        "sold_count": 1843,
        "category": null,
        "shop": {
          "id": "7495128284160625473",
          "name": "Trail Outfitters"
        },
        "country": "US",
        "images": [
          "https://p16-oec-general-useast5.ttcdn-us.com/tent.jpg"
        ],
        "price": {
          "amount": 149.99,
          "original": 199.99,
          "currency": "USD"
        },
        "brand": null,
        "tags": []
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "tiktok.shop.categories.products.list",
    "platform": "tiktok",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.003",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## TikTok的其他接口

- [TikTok 视频搜索](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [TikTok 视频详情](https://feedmcp.com/zh/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [TikTok 视频评论](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [TikTok 账号资料](https://feedmcp.com/zh/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [TikTok 账号的视频](https://feedmcp.com/zh/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [TikTok 热门搜索](https://feedmcp.com/zh/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [TikTok 广告搜索](https://feedmcp.com/zh/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [TikTok 广告详情](https://feedmcp.com/zh/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [TikTok Shop 商品搜索](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [TikTok Shop 商品详情](https://feedmcp.com/zh/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [TikTok Shop 商品评价](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [TikTok Shop 店铺的商品](https://feedmcp.com/zh/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [TikTok Shop 热销榜](https://feedmcp.com/zh/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [TikTok Shop 类目表](https://feedmcp.com/zh/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [TikTok Shop 带货达人](https://feedmcp.com/zh/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [TikTok 评论的回复](https://feedmcp.com/zh/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [TikTok 账号搜索](https://feedmcp.com/zh/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [TikTok 视频字幕](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### TikTok Shop 类目商品接口多少钱？

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

视频 ID 是视频链接 /video/ 后面的数字；账号用用户名（@ 后面那一串，不带 @）；TikTok Shop 商品用商品链接 /pdp/ 后面的数字，店铺用商品里的 shop.id。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `tiktok.shop.categories.products.list`。

## 相关问题解答与指南

- [指南：多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/tiktok/shop/categories/products/list/](https://feedmcp.com/zh/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
