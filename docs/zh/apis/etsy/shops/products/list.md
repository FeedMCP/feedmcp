---
title: "Etsy 店铺商品 API：每次 $0.003 | FeedMCP"
description: "一家 Etsy 店铺在卖的商品：标题、价格、划线价、主图，以及店铺评分和评价数，可按最新或价格排序，每页最多 48 个。 成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/etsy/shops/products/list/"
---
[数据接口](../../../../apis.md) / [Etsy](../../../etsy.md)


# Etsy 店铺商品 API

一家 Etsy 店铺在卖的商品：标题、价格、划线价、主图，以及店铺评分和评价数，可按最新或价格排序，每页最多 48 个。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/etsy/shops/products/list` |
| ID | `etsy.shops.products.list` |
| 价格 | **$0.003** / 次 |
| 返回 | 一页 商品对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 价格一般是美元，偶尔是英镑，以 `price.currency` 为准。`shop.rating` 和 `shop.review_count` 是整个店铺的，商品自己的评分用商品详情查。最多翻 10 页；翻页时不用再传排序，会沿用第一页的。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 店铺名（etsy.com/shop/ 后面那一段） |
| `url` | string | <span class="nw">二选一</span> | 店铺链接 |
| `sort` | `latest` / `price_asc` / `price_desc` | 否 | 排序：latest 最新、price_asc 价格从低到高、price_desc 价格从高到低，默认 `latest` |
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
| `shop.url` | string | 店铺或卖家主页链接 |
| `shop.review_count` | number | 店铺或卖家收到的评价数 |
| `rank` | number | 在列表里的名次，翻页后接着往下数 |

## 什么时候扣费

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=etsy.shops.products.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/etsy/shops/products/list?id=CaitlynMinimalist" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/etsy/shops/products/list",
    params={"id": "CaitlynMinimalist"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/etsy/shops/products/list?id=CaitlynMinimalist", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "etsy.shops.products.list",
  "params": {
    "id": "CaitlynMinimalist"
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
        "id": "1385996851",
        "platform": "etsy",
        "url": "https://www.etsy.com/listing/1385996851",
        "title": "Handmade ceramic mug 1",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "5855415",
          "name": "TrailMiaPottery",
          "rating": 4.9,
          "review_count": 417
        },
        "country": null,
        "images": [
          "https://i.etsystatic.com/a.jpg"
        ],
        "price": {
          "amount": 34,
          "original": 40,
          "currency": "USD"
        }
      },
      {
        "id": "1385996852",
        "platform": "etsy",
        "url": "https://www.etsy.com/listing/1385996852",
        "title": "Handmade ceramic mug 2",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "5855415",
          "name": "TrailMiaPottery",
          "rating": 4.9,
          "review_count": 417
        },
        "country": null,
        "images": [
          "https://i.etsystatic.com/a.jpg"
        ],
        "price": {
          "amount": 34,
          "original": 40,
          "currency": "USD"
        }
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "etsy.shops.products.list",
    "platform": "etsy",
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

## Etsy的其他接口

- [Etsy 商品搜索](https://feedmcp.com/zh/apis/etsy/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Etsy 商品详情](https://feedmcp.com/zh/apis/etsy/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### Etsy 店铺商品接口多少钱？

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 /listing/ 后面的数字；店铺用店铺名，在链接 /shop/ 后面；也可以直接传链接。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `etsy.shops.products.list`。

---

网页版: https://feedmcp.com/zh/apis/etsy/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/etsy/shops/products/list/](https://feedmcp.com/zh/apis/etsy/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
