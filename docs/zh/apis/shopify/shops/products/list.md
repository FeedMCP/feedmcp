---
title: "Shopify 店铺商品 API：每次 $0.003 | FeedMCP"
description: "一家 Shopify 店铺（独立站）的全部商品，新上架的在前：标题、价格、划线价、每个规格的价格、SKU 和是否有货、品牌、类型、标签、描述、图片和上架时间，每页最多 100 个。 成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/shopify/shops/products/list/"
---
[数据接口](../../../../apis.md) / [Shopify](../../../shopify.md)


# Shopify 店铺商品 API

一家 Shopify 店铺（独立站）的全部商品，新上架的在前：标题、价格、划线价、每个规格的价格、SKU 和是否有货、品牌、类型、标签、描述、图片和上架时间，每页最多 100 个。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/shopify/shops/products/list` |
| ID | `shopify.shops.products.list` |
| 价格 | **$0.003** / 次 |
| 返回 | 一页 商品对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 价格是店铺默认货币的标价，不随访客国家换算；读不到店铺货币时 `price.currency` 为 null。`in_stock` 按各规格能不能买算，平台不公开库存数。店铺换了自建页面、网址认不出来时，改传它的 myshopify.com 域名。网址不是 Shopify 店铺时返回 400，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `store` | string | 是 | 店铺网址，例如 allbirds.com；也可以传 myshopify.com 域名或店名 |
| `limit` | integer | 否 | 每页条数，默认 20，最多 100 |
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
| `price.max` | number | 价格区间的上限（淘宝、1688、闲鱼、得物、速卖通详情、阿里国际站和 Shopify，规格或数量不同价格不同时才有；amount 是最低价） |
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
| `variants[].sku` | string \| null | 商家自己的货号（只有 Shopify） |
| `brand` | string \| null | 品牌 |
| `in_stock` | boolean \| null | 是否有货 |
| `shop.url` | string | 店铺或卖家主页链接 |
| `posted_at` | string \| null | 发布或上架时间 |
| `rank` | number | 在列表里的名次，翻页后接着往下数 |
| `tags` | string[] | 促销、服务或商品标签 |

## 什么时候扣费

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=shopify.shops.products.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/shopify/shops/products/list?store=allbirds.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/shopify/shops/products/list",
    params={"store": "allbirds.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/shopify/shops/products/list?store=allbirds.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "shopify.shops.products.list",
  "params": {
    "store": "allbirds.com"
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
        "id": "7215632023631",
        "platform": "shopify",
        "url": "https://trail-outfitters.myshopify.com/products/insulated-water-bottle-1",
        "title": "Insulated Water Bottle 1",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": "Bottles",
        "shop": {
          "id": "trail-outfitters",
          "name": "trail-outfitters",
          "url": "https://trail-outfitters.myshopify.com"
        },
        "country": null,
        "images": [
          "https://cdn.shopify.com/s/files/1/a.jpg"
        ],
        "price": {
          "amount": 29,
          "original": 36,
          "currency": "USD",
          "max": 34
        },
        "brand": "Trail Outfitters",
        "description": "Keeps drinks cold for 24 hours.",
        "posted_at": "2026-12-30T15:00:34.000Z",
        "tags": [
          "new",
          "hydration"
        ],
        "in_stock": true,
        "variants": [
          {
            "id": "41315594666061",
            "options": {
              "variant": "24 oz"
            },
            "sku": "TB-24",
            "price": 29,
            "original": 36,
            "stock": null,
            "in_stock": true
          },
          {
            "id": "41315594666071",
            "options": {
              "variant": "32 oz"
            },
            "sku": "TB-32",
            "price": 34,
            "original": null,
            "stock": null,
            "in_stock": false
          }
        ]
      },
      {
        "id": "7215632023632",
        "platform": "shopify",
        "url": "https://trail-outfitters.myshopify.com/products/insulated-water-bottle-2",
        "title": "Insulated Water Bottle 2",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": "Bottles",
        "shop": {
          "id": "trail-outfitters",
          "name": "trail-outfitters",
          "url": "https://trail-outfitters.myshopify.com"
        },
        "country": null,
        "images": [
          "https://cdn.shopify.com/s/files/1/a.jpg"
        ],
        "price": {
          "amount": 29,
          "original": 36,
          "currency": "USD",
          "max": 34
        },
        "brand": "Trail Outfitters",
        "description": "Keeps drinks cold for 24 hours.",
        "posted_at": "2026-12-30T15:00:34.000Z",
        "tags": [
          "new",
          "hydration"
        ],
        "in_stock": true,
        "variants": [
          {
            "id": "41315594666062",
            "options": {
              "variant": "24 oz"
            },
            "sku": "TB-24",
            "price": 29,
            "original": 36,
            "stock": null,
            "in_stock": true
          },
          {
            "id": "41315594666072",
            "options": {
              "variant": "32 oz"
            },
            "sku": "TB-32",
            "price": 34,
            "original": null,
            "stock": null,
            "in_stock": false
          }
        ]
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "shopify.shops.products.list",
    "platform": "shopify",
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

## Shopify的其他接口

## 常见问题

### Shopify 店铺商品接口多少钱？

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

传店铺网址就行，例如 allbirds.com；也可以传 myshopify.com 域名或店名。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页，每页最多 100 条。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `shopify.shops.products.list`。

---

网页版: https://feedmcp.com/zh/apis/shopify/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/shopify/shops/products/list/](https://feedmcp.com/zh/apis/shopify/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
