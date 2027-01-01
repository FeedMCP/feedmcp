---
title: "eBay 已成交商品 API：每次 $0.006 | FeedMCP"
description: "按关键词查 eBay 最近卖出的商品：成交价、运费、成交日期、成色、卖家和主图，支持 13 个国家站，可设往前查多少天，每页 20 个，可往后翻页。 成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/ebay/products/sold/search/"
---
[数据接口](../../../../apis.md) / [eBay](../../../ebay.md)


# eBay 已成交商品 API

按关键词查 eBay 最近卖出的商品：成交价、运费、成交日期、成色、卖家和主图，支持 13 个国家站，可设往前查多少天，每页 20 个，可往后翻页。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/ebay/products/sold/search` |
| ID | `ebay.products.sold.search` |
| 价格 | **$0.006** / 次 |
| 返回 | 一页 商品对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 每页 20 条，按成交时间从近到远。`price.amount` 是 eBay 显示的成交价，不含运费；接受还价成交的，显示的可能是还价前的价。`sold_at` 只到日期。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词 |
| `country` | `US` / `GB` / `DE` / `AU` / `CA` / `FR` / `IT` / `ES` / `NL` / `AT` / `CH` / `IE` / `PL` | 否 | eBay 国家站，默认 US，默认 `US` |
| `days` | integer | 否 | 往前查多少天，默认 30，最多 90，默认 `30` |
| `min_price` | integer | 否 | 最低成交价（该国家站的币种） |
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
| `shop.review_count` | number | 店铺或卖家收到的评价数 |
| `shop.good_rate` | number | 店铺或卖家好评率，0–1（eBay、速卖通详情和亚马逊报价） |
| `condition` | string \| null | 成色，平台上的原文 |
| `listing_type` | string | 一口价还是拍卖，例如 Buy It Now、Auction |
| `sold_at` | string \| null | 成交日期 |
| `shipping` | {fee, from, text} | 运费、发货地和说明；fee 为 0 是包邮 |

## 什么时候扣费

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=ebay.products.sold.search&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/ebay/products/sold/search?keyword=pokemon+cards" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/ebay/products/sold/search",
    params={"keyword": "pokemon cards"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/ebay/products/sold/search?keyword=pokemon+cards", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "ebay.products.sold.search",
  "params": {
    "keyword": "pokemon cards"
  },
  "max_price": "0.006"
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
        "id": "318739239571",
        "platform": "ebay",
        "url": "https://www.ebay.com/itm/318739239571",
        "title": "Trading card 1",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": null,
          "name": "trailoutfitters",
          "review_count": 2300,
          "good_rate": 0.999
        },
        "country": "US",
        "images": [
          "https://i.ebayimg.com/images/g/a/s-l1600.jpg"
        ],
        "price": {
          "amount": 2.99,
          "original": null,
          "currency": "USD"
        },
        "condition": "Pre-Owned",
        "sold_at": "2026-12-30T00:00:00.000Z",
        "listing_type": "Auction",
        "shipping": {
          "fee": 1.5,
          "from": null,
          "text": null
        }
      },
      {
        "id": "318739239572",
        "platform": "ebay",
        "url": "https://www.ebay.com/itm/318739239572",
        "title": "Trading card 2",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": null,
          "name": "trailoutfitters",
          "review_count": 2300,
          "good_rate": 0.999
        },
        "country": "US",
        "images": [
          "https://i.ebayimg.com/images/g/a/s-l1600.jpg"
        ],
        "price": {
          "amount": 2.99,
          "original": null,
          "currency": "USD"
        },
        "condition": "Pre-Owned",
        "sold_at": "2026-12-30T00:00:00.000Z",
        "listing_type": "Auction",
        "shipping": {
          "fee": 1.5,
          "from": null,
          "text": null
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
    "endpoint": "ebay.products.sold.search",
    "platform": "ebay",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.006",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## eBay的其他接口

- [eBay 商品搜索](https://feedmcp.com/zh/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [eBay 商品详情](https://feedmcp.com/zh/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003

## 常见问题

### eBay 已成交商品接口多少钱？

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 /itm/ 后面的数字；也可以直接传商品链接，国家站以链接为准。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `ebay.products.sold.search`。

---

网页版: https://feedmcp.com/zh/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/ebay/products/sold/search/](https://feedmcp.com/zh/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
