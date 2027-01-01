---
title: "Google 购物历史价格 API：每次 $0.003 | FeedMCP"
description: "一个 Google 购物商品近一年在各家店的价格走势：每家店的最新价、最低价、最高价和出现日期，以及每次变价的日期和价格，一般 3–5 家店，支持 42 个国家和地区。 成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/google_shopping/products/price_history/get/"
---
[数据接口](../../../../apis.md) / [Google 购物](../../../google_shopping.md)


# Google 购物历史价格 API

一个 Google 购物商品近一年在各家店的价格走势：每家店的最新价、最低价、最高价和出现日期，以及每次变价的日期和价格，一般 3–5 家店，支持 42 个国家和地区。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/google_shopping/products/price_history/get` |
| ID | `google_shopping.products.price_history.get` |
| 价格 | **$0.003** / 次 |
| 返回 | 一个 商品对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 返回统一的商品对象，价格走势在 `store_prices` 里，一家店一条；标题和现在的报价用搜索和各店报价查。有哪些店由 Google 决定，每次可能不完全一样。`country` 要和搜索时一样。没有记录的商品返回 404，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 是 | 商品 ID：google_shopping.products.search 结果里的 id，要选 multi_store 是 true 的 |
| `country` | `US` / `GB` / `CA` / `AU` / `NZ` / `IE` / `DE` / `AT` / `CH` / `FR` / `BE` / `NL` / `IT` / `ES` / `PT` / `SE` / `NO` / `DK` / `FI` / `PL` / `CZ` / `GR` / `TR` / `AE` / `SA` / `ZA` / `IN` / `JP` / `KR` / `TW` / `HK` / `SG` / `MY` / `TH` / `VN` / `PH` / `ID` / `BR` / `MX` / `AR` / `CL` / `CO` | 否 | 哪个国家或地区，默认 US，要和搜索时一样；价格用当地货币，默认 `US` |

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
| `store_prices[].store` | string | 商家名（只有 Google 购物历史价格） |
| `store_prices[].latest / lowest / highest` | {price, date} | 这家店的最新价、最低价和最高价，以及哪天出现的；币种同 price.currency |
| `store_prices[].points` | {date, price}[] | 每次变价的日期和新价格，按时间从早到晚；价格没变的日子不列 |

## 什么时候扣费

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=google_shopping.products.price_history.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_shopping/products/price_history/get?id=8872191029708993919" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_shopping/products/price_history/get",
    params={"id": "8872191029708993919"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_shopping/products/price_history/get?id=8872191029708993919", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "google_shopping.products.price_history.get",
  "params": {
    "id": "8872191029708993919"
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
    "item": {
      "id": "8872191029708993919",
      "platform": "google_shopping",
      "url": null,
      "title": null,
      "images": [],
      "price": {
        "amount": null,
        "original": null,
        "currency": "USD"
      },
      "rating": null,
      "review_count": null,
      "sold_count": null,
      "category": null,
      "shop": null,
      "country": "US",
      "store_prices": [
        {
          "store": "Trail Outfitters",
          "latest": {
            "price": 39.95,
            "date": "2026-12-31"
          },
          "lowest": {
            "date": "2026-12-30",
            "price": 35
          },
          "highest": {
            "date": "2026-12-28",
            "price": 49.95
          },
          "points": [
            {
              "date": "2026-12-28",
              "price": 49.95
            },
            {
              "date": "2026-12-30",
              "price": 35
            },
            {
              "date": "2026-12-31",
              "price": 39.95
            }
          ]
        }
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "google_shopping.products.price_history.get",
    "platform": "google_shopping",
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

## Google 购物的其他接口

- [Google 购物搜索](https://feedmcp.com/zh/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Google 购物各店报价](https://feedmcp.com/zh/apis/google_shopping/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Google 购物商品评价](https://feedmcp.com/zh/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003

## 常见问题

### Google 购物历史价格接口多少钱？

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

搜索用关键词，用 country 选国家；查各店报价、评价和历史价格用搜索结果里的 id，选 multi_store 是 true 的。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `google_shopping.products.price_history.get`。

---

网页版: https://feedmcp.com/zh/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/google_shopping/products/price_history/get/](https://feedmcp.com/zh/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
