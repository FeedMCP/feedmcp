---
title: "沃尔玛类目商品 API：每次 $0.003 | FeedMCP"
description: "一个沃尔玛美国站类目下的商品：标题、价格、原价、评分、评价数、是否有货、卖家和主图，可按销量、评分、新品或价格排序，每页约 40 个，最多 25 页。 成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/walmart/categories/products/list/"
---
[数据接口](../../../../apis.md) / [沃尔玛](../../../walmart.md)


# 沃尔玛类目商品 API

一个沃尔玛美国站类目下的商品：标题、价格、原价、评分、评价数、是否有货、卖家和主图，可按销量、评分、新品或价格排序，每页约 40 个，最多 25 页。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/walmart/categories/products/list` |
| ID | `walmart.categories.products.list` |
| 价格 | **$0.003** / 次 |
| 返回 | 一页 商品对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 只有美国站。在沃尔玛网站打开一个类目，链接末尾的数字就是类目编号，例如 `3944_1089430_37807`，直接传链接也行。翻页时不用再传排序，会沿用第一页的；平台会在后面几页重复放少数商品，按 `id` 去重就行。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `category` | string | <span class="nw">二选一</span> | 类目编号：类目链接末尾的数字，各级用下划线连着，例如 3944_1089430_37807 |
| `url` | string | <span class="nw">二选一</span> | 类目链接（walmart.com/browse/… 或 walmart.com/cp/…） |
| `sort` | `default` / `sales` / `rating` / `latest` / `price_asc` / `price_desc` | 否 | 排序：default 默认、sales 畅销、rating 评分高、latest 新品、price_asc 价格从低到高、price_desc 价格从高到低，默认 `default` |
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
| `in_stock` | boolean \| null | 是否有货 |
| `rank` | number | 在列表里的名次，翻页后接着往下数 |

## 什么时候扣费

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=walmart.categories.products.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/walmart/categories/products/list?category=3944_1089430_37807" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/walmart/categories/products/list",
    params={"category": "3944_1089430_37807"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/walmart/categories/products/list?category=3944_1089430_37807", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "walmart.categories.products.list",
  "params": {
    "category": "3944_1089430_37807"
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
        "id": "785624931",
        "platform": "walmart",
        "url": "https://www.walmart.com/ip/785624931",
        "title": "Insulated water bottle 1",
        "rating": 4.2,
        "review_count": 3652,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": null,
          "name": "Walmart.com"
        },
        "country": "US",
        "images": [
          "https://i5.walmartimages.com/seo/a.jpg"
        ],
        "price": {
          "amount": 16.99,
          "original": 21.98,
          "currency": "USD"
        },
        "in_stock": true
      },
      {
        "id": "785624932",
        "platform": "walmart",
        "url": "https://www.walmart.com/ip/785624932",
        "title": "Insulated water bottle 2",
        "rating": 4.2,
        "review_count": 3652,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": null,
          "name": "Walmart.com"
        },
        "country": "US",
        "images": [
          "https://i5.walmartimages.com/seo/a.jpg"
        ],
        "price": {
          "amount": 16.99,
          "original": 21.98,
          "currency": "USD"
        },
        "in_stock": true
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "walmart.categories.products.list",
    "platform": "walmart",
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

## 沃尔玛的其他接口

- [沃尔玛商品搜索](https://feedmcp.com/zh/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [沃尔玛商品详情](https://feedmcp.com/zh/apis/walmart/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [沃尔玛商品评价](https://feedmcp.com/zh/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### 沃尔玛类目商品接口多少钱？

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 /ip/ 后面的数字；类目是类目链接末尾的数字，例如 3944_1089430_37807；也可以直接传链接。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `walmart.categories.products.list`。

---

网页版: https://feedmcp.com/zh/apis/walmart/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/walmart/categories/products/list/](https://feedmcp.com/zh/apis/walmart/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
