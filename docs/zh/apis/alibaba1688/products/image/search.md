---
title: "1688 以图搜货 API：每次 $0.025 | FeedMCP"
description: "传一张商品图片的链接，在 1688 找最像的 5 个货源：标题、价格、起订量、成交数、供应商和主图。 成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/alibaba1688/products/image/search/"
---
[数据接口](../../../../apis.md) / [1688](../../../alibaba1688.md)


# 1688 以图搜货 API

传一张商品图片的链接，在 1688 找最像的 5 个货源：标题、价格、起订量、成交数、供应商和主图。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/alibaba1688/products/image/search` |
| ID | `alibaba1688.products.image.search` |
| 价格 | **$0.025** / 次 |
| 返回 | 一页 商品对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 图片要能公开打开（https 链接），主体清楚的白底图效果最好。一次返回最像的 5 个，没有下一页。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `image_url` | string | 是 | 图片链接，https 开头、不用登录就能打开 |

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
| `min_order / unit` | number / string | 起订量和计量单位（1688 和阿里国际站） |
| `rank` | number | 在列表里的名次，翻页后接着往下数 |

## 什么时候扣费

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=alibaba1688.products.image.search&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/alibaba1688/products/image/search?image_url=https%3A%2F%2Fcbu01.alicdn.com%2Fimg%2Fibank%2FO1CN01qAwasY1qkcoeTVs8f_%21%212218386935534-0-cib.jpg" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/alibaba1688/products/image/search",
    params={"image_url": "https://cbu01.alicdn.com/img/ibank/O1CN01qAwasY1qkcoeTVs8f_!!2218386935534-0-cib.jpg"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/alibaba1688/products/image/search?image_url=https%3A%2F%2Fcbu01.alicdn.com%2Fimg%2Fibank%2FO1CN01qAwasY1qkcoeTVs8f_%21%212218386935534-0-cib.jpg", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "alibaba1688.products.image.search",
  "params": {
    "image_url": "https://cbu01.alicdn.com/img/ibank/O1CN01qAwasY1qkcoeTVs8f_!!2218386935534-0-cib.jpg"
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
    "items": [
      {
        "id": "1079480908331",
        "platform": "alibaba1688",
        "url": "https://detail.1688.com/offer/1079480908331.html",
        "title": "真空保温杯 1",
        "rating": null,
        "review_count": null,
        "sold_count": 96,
        "category": null,
        "shop": {
          "id": null,
          "name": "某某杯业有限公司"
        },
        "country": "CN",
        "images": [
          "https://cbu01.alicdn.com/img/b.jpg"
        ],
        "price": {
          "amount": 10.5,
          "original": null,
          "currency": "CNY"
        },
        "min_order": 1,
        "rank": 1
      },
      {
        "id": "1079480908332",
        "platform": "alibaba1688",
        "url": "https://detail.1688.com/offer/1079480908332.html",
        "title": "真空保温杯 2",
        "rating": null,
        "review_count": null,
        "sold_count": 96,
        "category": null,
        "shop": {
          "id": null,
          "name": "某某杯业有限公司"
        },
        "country": "CN",
        "images": [
          "https://cbu01.alicdn.com/img/b.jpg"
        ],
        "price": {
          "amount": 10.5,
          "original": null,
          "currency": "CNY"
        },
        "min_order": 1,
        "rank": 2
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "alibaba1688.products.image.search",
    "platform": "alibaba1688",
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

## 1688的其他接口

- [1688 商品搜索](https://feedmcp.com/zh/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.01
- [1688 商品详情](https://feedmcp.com/zh/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.01
- [1688 商品评价](https://feedmcp.com/zh/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 店铺资料](https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [1688 店铺的商品](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 工厂搜索](https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 工厂的商品](https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0079
- [1688 工厂档案](https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### 1688 以图搜货接口多少钱？

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 /offer/ 后面的数字；也可以直接传商品链接。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `alibaba1688.products.image.search`。

---

网页版: https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/alibaba1688/products/image/search/](https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
