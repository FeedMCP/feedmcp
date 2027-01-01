---
title: "Temu 商品详情 API：每次 $0.01 | FeedMCP"
description: "一个 Temu 商品的标题、价格、原价、评分、评价数、销量、类目、各规格的价格和库存、参数、图片、视频，以及店铺评分、粉丝数和总销量。 成功取到数据一次 $0.01。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/temu/products/get/"
---
[数据接口](../../../apis.md) / [Temu](../../temu.md)


# Temu 商品详情 API

一个 Temu 商品的标题、价格、原价、评分、评价数、销量、类目、各规格的价格和库存、参数、图片、视频，以及店铺评分、粉丝数和总销量。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/temu/products/get` |
| ID | `temu.products.get` |
| 价格 | **$0.01** / 次 |
| 返回 | 一个 商品对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 只有美国站。不存在的商品可能等到超时，不收费。`sold_count` 是平台显示的约数。Temu 的价格变动快，搜索结果和详情里的价格偶尔不一样，以详情为准。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品 ID（goods_id= 或 -g- 后面的数字） |
| `url` | string | <span class="nw">二选一</span> | 商品链接 |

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
| `variants[].image` | string \| null | 这个规格的图片 |
| `brand` | string \| null | 品牌 |
| `in_stock` | boolean \| null | 是否有货 |
| `shop.url` | string | 店铺或卖家主页链接 |
| `shop.products` | number | 店铺或卖家在售的件数 |
| `attributes` | {name, value}[] | 商品参数，例如 {"name": "材质", "value": "不锈钢"}；京东各规格里是这个规格的名字 |
| `videos` | string[] | 商品视频链接（Temu、Shopee、速卖通和阿里国际站的商品详情） |

## 什么时候扣费

成功取到数据一次 $0.01。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=temu.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/temu/products/get?id=601099525507315" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/temu/products/get",
    params={"id": "601099525507315"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/temu/products/get?id=601099525507315", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "temu.products.get",
  "params": {
    "id": "601099525507315"
  },
  "max_price": "0.01"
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
      "id": "601099525507315",
      "platform": "temu",
      "url": "https://www.temu.com/goods.html?goods_id=601099525507315",
      "title": "Water bottle 16oz",
      "rating": 4.8,
      "review_count": 1795,
      "sold_count": 63182,
      "category": "Hydration & Filtration",
      "shop": {
        "id": "149516955499",
        "name": "Trail Outfitters",
        "rating": 4.8,
        "followers": 739,
        "products": 10,
        "sold_count": 700000,
        "url": "https://www.temu.com/mall.html?mall_id=149516955499"
      },
      "country": "US",
      "images": [
        "https://img.kwcdn.com/a.jpg"
      ],
      "price": {
        "amount": 6.88,
        "original": 47.39,
        "currency": "USD"
      },
      "description": null,
      "brand": null,
      "in_stock": true,
      "variants": [
        {
          "id": "17592256129664",
          "options": {
            "Color": "White"
          },
          "price": 6.89,
          "original": 47.39,
          "stock": 105,
          "in_stock": true,
          "image": "https://img.kwcdn.com/b.jpg"
        }
      ],
      "attributes": [
        {
          "name": "Capacity",
          "value": "1L And Below"
        }
      ],
      "videos": [
        "https://goods-vod.kwcdn.com/a.mp4"
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "temu.products.get",
    "platform": "temu",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.01",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## Temu的其他接口

- [Temu 商品搜索](https://feedmcp.com/zh/apis/temu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### Temu 商品详情接口多少钱？

成功取到数据一次 $0.01。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接里 goods_id= 后面或 -g- 后面的数字；也可以直接传商品链接。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `temu.products.get`。

---

网页版: https://feedmcp.com/zh/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/temu/products/get/](https://feedmcp.com/zh/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
