---
title: "Google 购物搜索 API：每次 $0.003 | FeedMCP"
description: "按关键词搜 Google 购物，一次比较多个商家的价格：标题、价格、划线价、商家、评分、评价数、配送说明、优惠标签和主图，支持 42 个国家和地区，可按价格区间筛选，每页 20–40 个。 成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/google_shopping/products/search/"
---
[数据接口](../../../apis.md) / [Google 购物](../../google_shopping.md)


# Google 购物搜索 API

按关键词搜 Google 购物，一次比较多个商家的价格：标题、价格、划线价、商家、评分、评价数、配送说明、优惠标签和主图，支持 42 个国家和地区，可按价格区间筛选，每页 20–40 个。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/google_shopping/products/search` |
| ID | `google_shopping.products.search` |
| 价格 | **$0.003** / 次 |
| 返回 | 一页 商品对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 同一个商品常有几家在卖，会各占一条，`id` 相同、`shop.name` 和价格不同。`multi_store` 是 true 的，`id` 可以接着查各店报价、评价和历史价格；是 false 的只有一家在卖，`id` 查不了。`url` 打开的是 Google 的商品页，上面有去各商家的链接。只有月供的合约机 `price.amount` 为 null，月供写在 `tags` 里。搜索是模糊匹配，关键词写具体一些更准。没搜到不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词 |
| `country` | `US` / `GB` / `CA` / `AU` / `NZ` / `IE` / `DE` / `AT` / `CH` / `FR` / `BE` / `NL` / `IT` / `ES` / `PT` / `SE` / `NO` / `DK` / `FI` / `PL` / `CZ` / `GR` / `TR` / `AE` / `SA` / `ZA` / `IN` / `JP` / `KR` / `TW` / `HK` / `SG` / `MY` / `TH` / `VN` / `PH` / `ID` / `BR` / `MX` / `AR` / `CL` / `CO` | 否 | 哪个国家或地区的 Google 购物，默认 US；价格用当地货币，默认 `US` |
| `sort` | `default` / `price_desc` / `rating` | 否 | 排序：default 相关度、price_desc 价格从高到低、rating 评分从高到低，默认 `default` |
| `min_price` | integer | 否 | 最低价（当地货币） |
| `max_price` | integer | 否 | 最高价（当地货币） |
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
| `condition` | string \| null | 成色，平台上的原文 |
| `multi_store` | boolean | true 表示 id 可以接着查各店报价、评价和历史价格（只有 Google 购物搜索） |
| `tags` | string[] | 促销、服务或商品标签 |
| `shipping` | {fee, from, text} | 运费、发货地和说明；fee 为 0 是包邮 |

## 什么时候扣费

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=google_shopping.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_shopping/products/search?keyword=wireless+earbuds" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_shopping/products/search",
    params={"keyword": "wireless earbuds"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_shopping/products/search?keyword=wireless+earbuds", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "google_shopping.products.search",
  "params": {
    "keyword": "wireless earbuds"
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
        "id": "16265857440053998700",
        "platform": "google_shopping",
        "url": "https://www.google.com/search?ibp=oshop&prds=gpcid:16265857440053998700",
        "title": "Wireless earbuds 1",
        "rating": 4.3,
        "review_count": 1600,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": null,
          "name": "Trail Outfitters"
        },
        "country": "US",
        "images": [
          "https://encrypted-tbn1.gstatic.com/shopping?q=tbn:a"
        ],
        "price": {
          "amount": 39.95,
          "original": 110,
          "currency": "USD"
        },
        "condition": null,
        "tags": [
          "63% OFF"
        ],
        "shipping": {
          "fee": 0,
          "from": null,
          "text": "Free delivery"
        },
        "multi_store": true
      },
      {
        "id": "16265857440053998701",
        "platform": "google_shopping",
        "url": "https://www.google.com/search?ibp=oshop&prds=gpcid:16265857440053998701",
        "title": "Wireless earbuds 2",
        "rating": 4.3,
        "review_count": 1600,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": null,
          "name": "Trail Outfitters"
        },
        "country": "US",
        "images": [
          "https://encrypted-tbn1.gstatic.com/shopping?q=tbn:a"
        ],
        "price": {
          "amount": 39.95,
          "original": 110,
          "currency": "USD"
        },
        "condition": null,
        "tags": [
          "63% OFF"
        ],
        "shipping": {
          "fee": 0,
          "from": null,
          "text": "Free delivery"
        },
        "multi_store": true
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "google_shopping.products.search",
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

- [Google 购物各店报价](https://feedmcp.com/zh/apis/google_shopping/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Google 购物商品评价](https://feedmcp.com/zh/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Google 购物历史价格](https://feedmcp.com/zh/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003

## 常见问题

### Google 购物搜索接口多少钱？

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

搜索用关键词，用 country 选国家；查各店报价、评价和历史价格用搜索结果里的 id，选 multi_store 是 true 的。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `google_shopping.products.search`。

---

网页版: https://feedmcp.com/zh/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/google_shopping/products/search/](https://feedmcp.com/zh/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
