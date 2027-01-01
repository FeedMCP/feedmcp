---
title: "Shopee 商品资料和规格 API：每次 $0.003 | FeedMCP"
description: "一个 Shopee 商品的标题、描述、品牌、类目、每个规格有没有货、参数、图片、视频和店铺资料（评分、粉丝数、商品数），支持 9 个国家站。不含价格和销量，要价格请用商品搜索。 成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/shopee/products/get/"
---
[数据接口](../../../apis.md) / [Shopee](../../shopee.md)


# Shopee 商品资料和规格 API

一个 Shopee 商品的标题、描述、品牌、类目、每个规格有没有货、参数、图片、视频和店铺资料（评分、粉丝数、商品数），支持 9 个国家站。不含价格和销量，要价格请用商品搜索。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/shopee/products/get` |
| ID | `shopee.products.get` |
| 价格 | **$0.003** / 次 |
| 返回 | 一个 商品对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 没有价格、销量和评分，这几项都是 null；价格用[Shopee 搜索](https://feedmcp.com/zh/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)查。`variants` 里每个规格写明有没有货，不给具体件数。`id` 要和 `country` 对上，传商品链接就不用管。不存在的商品返回 404，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品 ID，写成「店铺 ID.商品 ID」（搜索结果里的 id） |
| `url` | string | <span class="nw">二选一</span> | 商品链接（shopee.sg/product/… 或 …-i.店铺ID.商品ID） |
| `country` | `SG` / `MY` / `TH` / `PH` / `VN` / `ID` / `TW` / `BR` / `MX` | 否 | 商品在哪个国家站，用 id 时要传对；用 url 时以链接为准，默认 `SG` |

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
| `variants[].in_stock` | boolean \| null | 这个规格有没有货（得物各尺码价格和 Shopee） |
| `brand` | string \| null | 品牌 |
| `in_stock` | boolean \| null | 是否有货 |
| `shop.url` | string | 店铺或卖家主页链接 |
| `shop.products` | number | 店铺或卖家在售的件数 |
| `location` | string \| null | 商品所在地 |
| `posted_at` | string \| null | 发布或上架时间 |
| `tags` | string[] | 促销、服务或商品标签 |
| `options` | {name, values}[] | 可选规格（抖音、得物、Etsy、Shopee 和阿里国际站，不分规格给价格） |
| `attributes` | {name, value}[] | 商品参数，例如 {"name": "材质", "value": "不锈钢"}；京东各规格里是这个规格的名字 |
| `videos` | string[] | 商品视频链接（Temu、Shopee、速卖通和阿里国际站的商品详情） |

## 什么时候扣费

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=shopee.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/shopee/products/get?id=365724912.9329460325" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/shopee/products/get",
    params={"id": "365724912.9329460325"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/shopee/products/get?id=365724912.9329460325", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "shopee.products.get",
  "params": {
    "id": "365724912.9329460325"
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
      "id": "365724912.9329460325",
      "platform": "shopee",
      "url": "https://shopee.sg/product/365724912/9329460325",
      "title": "Water bottle",
      "rating": null,
      "review_count": null,
      "sold_count": null,
      "category": "Bowls & Feeders",
      "shop": {
        "id": "365724912",
        "name": "Some Shop",
        "url": "https://shopee.sg/shop/365724912",
        "rating": 4.9,
        "followers": 207,
        "products": 76
      },
      "country": "SG",
      "images": [
        "https://down-sg.img.susercontent.com/file/a"
      ],
      "price": {
        "amount": null,
        "original": null,
        "currency": "SGD"
      },
      "description": "Durable and solid.",
      "brand": "Brand",
      "in_stock": true,
      "location": null,
      "posted_at": "2021-03-21T04:23:59.000Z",
      "options": [
        {
          "name": "Color",
          "values": [
            "Green"
          ]
        },
        {
          "name": "Size",
          "values": [
            "3pcs"
          ]
        }
      ],
      "variants": [
        {
          "id": "136438420327",
          "price": null,
          "original": null,
          "stock": null,
          "in_stock": true,
          "options": {
            "Color": "Green",
            "Size": "3pcs"
          }
        }
      ],
      "attributes": [
        {
          "name": "Volume Capacity",
          "value": "30ml"
        }
      ],
      "videos": [],
      "tags": []
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "shopee.products.get",
    "platform": "shopee",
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

## Shopee的其他接口

- [Shopee 商品搜索](https://feedmcp.com/zh/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0099
- [Shopee 商品评价](https://feedmcp.com/zh/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0203

## 常见问题

### Shopee 商品资料和规格接口多少钱？

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 写成「店铺 ID.商品 ID」，例如 365724912.9329460325，就是搜索结果里的 id，要和 country 一起传；直接传商品链接更省事，国家站以链接为准。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `shopee.products.get`。

---

网页版: https://feedmcp.com/zh/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/shopee/products/get/](https://feedmcp.com/zh/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
