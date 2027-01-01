---
title: "Temu 商品搜索 API：每次 $0.006 | FeedMCP"
description: "按关键词搜 Temu 美国站商品：标题、价格、原价、评分、评价数、销量、店铺 ID 和主图，可按销量、最新或价格排序，一次约 20 个，没有下一页。 成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/temu/products/search/"
---
[数据接口](../../../apis.md) / [Temu](../../temu.md)


# Temu 商品搜索 API

按关键词搜 Temu 美国站商品：标题、价格、原价、评分、评价数、销量、店铺 ID 和主图，可按销量、最新或价格排序，一次约 20 个，没有下一页。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/temu/products/search` |
| ID | `temu.products.search` |
| 价格 | **$0.006** / 次 |
| 返回 | 一页 商品对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 只有美国站，价格是美元。一次约 20 条，没有下一页；想要更多就换关键词或换排序。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词 |
| `sort` | `default` / `sales` / `latest` / `price_asc` / `price_desc` | 否 | 排序：default 综合、sales 销量优先、latest 最新上架、price_asc 价格从低到高、price_desc 价格从高到低，默认 `default` |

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

## 什么时候扣费

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=temu.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/temu/products/search?keyword=water+bottle" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/temu/products/search",
    params={"keyword": "water bottle"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/temu/products/search?keyword=water+bottle", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "temu.products.search",
  "params": {
    "keyword": "water bottle"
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
        "id": "601099558406241",
        "platform": "temu",
        "url": "https://www.temu.com/goods.html?goods_id=601099558406241",
        "title": "Water bottle 16oz 1",
        "rating": 4.7,
        "review_count": 9,
        "sold_count": 2500,
        "category": null,
        "shop": {
          "id": "5551997124631",
          "name": null
        },
        "country": "US",
        "images": [
          "https://img.kwcdn.com/a.jpg"
        ],
        "price": {
          "amount": 3.68,
          "original": 13.7,
          "currency": "USD"
        }
      },
      {
        "id": "601099558406242",
        "platform": "temu",
        "url": "https://www.temu.com/goods.html?goods_id=601099558406242",
        "title": "Water bottle 16oz 2",
        "rating": 4.7,
        "review_count": 9,
        "sold_count": 2500,
        "category": null,
        "shop": {
          "id": "5551997124631",
          "name": null
        },
        "country": "US",
        "images": [
          "https://img.kwcdn.com/a.jpg"
        ],
        "price": {
          "amount": 3.68,
          "original": 13.7,
          "currency": "USD"
        }
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "temu.products.search",
    "platform": "temu",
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

## Temu的其他接口

- [Temu 商品详情](https://feedmcp.com/zh/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.01

## 常见问题

### Temu 商品搜索接口多少钱？

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接里 goods_id= 后面或 -g- 后面的数字；也可以直接传商品链接。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `temu.products.search`。

---

网页版: https://feedmcp.com/zh/apis/temu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/temu/products/search/](https://feedmcp.com/zh/apis/temu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
