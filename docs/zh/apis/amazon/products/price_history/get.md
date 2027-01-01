---
title: "亚马逊商品历史价格 API：每次 $0.025 | FeedMCP"
description: "一个亚马逊商品过去的价格走势：一天一行，分购物车价、亚马逊自营价、第三方新品最低价和 FBA 新品最低价，附有记录以来的最低价、最高价和出现日期，以及当前价格、评分和是否有货，最多能看 10 年。 成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/amazon/products/price_history/get/"
---
[数据接口](../../../../apis.md) / [亚马逊](../../../amazon.md)


# 亚马逊商品历史价格 API

一个亚马逊商品过去的价格走势：一天一行，分购物车价、亚马逊自营价、第三方新品最低价和 FBA 新品最低价，附有记录以来的最低价、最高价和出现日期，以及当前价格、评分和是否有货，最多能看 10 年。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/amazon/products/price_history/get` |
| ID | `amazon.products.price_history.get` |
| 价格 | **$0.025** / 次 |
| 返回 | 一个 商品对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 一般 10–20 秒，超时时间建议设 60 秒。`points` 一天一行，价格没变的日子不列，所以行数会比 `days` 少。最低价和最高价按全部历史算，不受 `days` 影响；偶尔有卖家标错价，会让最低价低得离谱。没有记录的商品返回 404，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品 ID，即 ASIN（/dp/ 后面的 10 位） |
| `url` | string | <span class="nw">二选一</span> | 商品链接 |
| `country` | `US` / `GB` / `DE` / `FR` / `IT` / `ES` / `CA` / `IN` / `JP` | 否 | 亚马逊国家站，默认 US；传商品链接时以链接为准，默认 `US` |
| `days` | integer | 否 | 看最近多少天，默认 180，最多 3650，默认 `180` |

## 返回字段

`data.item` 是一个「商品」对象，所有平台字段相同：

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
| `in_stock` | boolean \| null | 是否有货 |
| `posted_at` | string \| null | 发布或上架时间 |
| `price_history.lowest / highest` | {price, date} | 有记录以来的最低价和最高价，以及哪天出现的（只有亚马逊历史价格） |
| `price_history.basis` | string | 最低价、最高价按哪种价格算：buy_box 购物车价、amazon 亚马逊自营、new 第三方新品最低价、new_fba 亚马逊配送的第三方新品最低价 |
| `price_history.points` | {date, buy_box, amazon, new, new_fba}[] | 一天一行，是当天结束时的价格，价格没变的日子不列；null 是那时没有这种报价，从来没有过的价格不列 |
| `price_history.tracked_since / updated_at` | string | 从什么时候开始有记录，最近一次更新时间 |

## 什么时候扣费

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=amazon.products.price_history.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/amazon/products/price_history/get?id=B0BN72FYFG" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/amazon/products/price_history/get",
    params={"id": "B0BN72FYFG"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/amazon/products/price_history/get?id=B0BN72FYFG", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "amazon.products.price_history.get",
  "params": {
    "id": "B0BN72FYFG"
  },
  "max_price": "0.025"
}
```

## 返回示例

示例数据是虚构的，格式和真实返回一致。

```json
{
  "code": "ok",
  "request_id": "req_7Qm2kXb9TzLp",
  "data": {
    "item": {
      "id": "B0BN72FYFG",
      "platform": "amazon",
      "url": "https://www.amazon.com/dp/B0BN72FYFG",
      "title": "Insulated Water Bottle 24oz",
      "rating": 4.4,
      "review_count": 1136,
      "sold_count": null,
      "category": "Water Bottles",
      "shop": null,
      "country": "US",
      "images": [
        "https://m.media-amazon.com/images/I/a.jpg"
      ],
      "price": {
        "amount": 17.99,
        "original": 29.99,
        "currency": "USD"
      },
      "brand": "Trail Outfitters",
      "in_stock": true,
      "posted_at": "2025-01-02T00:00:00.000Z",
      "price_history": {
        "tracked_since": "2025-01-10T08:00:00.000Z",
        "updated_at": "2025-11-18T09:26:00.000Z",
        "basis": "buy_box",
        "lowest": {
          "price": 17.99,
          "date": "2025-11-18"
        },
        "highest": {
          "price": 24.99,
          "date": "2025-01-10"
        },
        "points": [
          {
            "date": "2025-05-23",
            "buy_box": 24.99,
            "amazon": null,
            "new": 23.5
          },
          {
            "date": "2025-09-01",
            "buy_box": 19.99,
            "amazon": null,
            "new": 23.5
          },
          {
            "date": "2025-10-02",
            "buy_box": 19.99,
            "amazon": 18.99,
            "new": 23.5
          },
          {
            "date": "2025-11-18",
            "buy_box": 17.99,
            "amazon": 18.99,
            "new": 23.5
          }
        ]
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "amazon.products.price_history.get",
    "platform": "amazon",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.025",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## 亚马逊的其他接口

- [亚马逊商品搜索](https://feedmcp.com/zh/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.01
- [亚马逊商品详情](https://feedmcp.com/zh/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [亚马逊各卖家报价](https://feedmcp.com/zh/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [亚马逊商品库存](https://feedmcp.com/zh/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0087
- [亚马逊卖家的商品](https://feedmcp.com/zh/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [亚马逊商品评价](https://feedmcp.com/zh/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [亚马逊畅销榜](https://feedmcp.com/zh/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [亚马逊类目商品](https://feedmcp.com/zh/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03

## 常见问题

### 亚马逊商品历史价格接口多少钱？

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是 ASIN：商品链接 /dp/ 后面的 10 位字母数字；也可以直接传商品链接，国家站以链接为准。卖家 ID 以 A 开头，在链接的 seller= 或 me= 后面。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `amazon.products.price_history.get`。

---

网页版: https://feedmcp.com/zh/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/amazon/products/price_history/get/](https://feedmcp.com/zh/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
