---
title: "得物商品搜索 API：每次 $0.0159 | FeedMCP"
description: "按关键词或货号搜得物国际站（POIZON）的商品：英文标题、货号、品牌、类目、发售日期、最低价、销量和主图，每页 20 个，可往后翻页。价格是韩元；中文、英文关键词都行。 成功取到数据一次 $0.0159。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/dewu/products/search/"
---
[数据接口](../../../apis.md) / [得物](../../dewu.md)


# 得物商品搜索 API

按关键词或货号搜得物国际站（POIZON）的商品：英文标题、货号、品牌、类目、发售日期、最低价、销量和主图，每页 20 个，可往后翻页。价格是韩元；中文、英文关键词都行。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/dewu/products/search` |
| ID | `dewu.products.search` |
| 价格 | **$0.0159** / 次 |
| 返回 | 一页 商品对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 数据来自得物国际站（POIZON），价格是韩元，和国内得物的价格不是一回事。返回的 `id` 是国际站编号，不能直接查国内价格：先拿它查[各尺码价格](https://feedmcp.com/zh/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)，那里的 `spu_id` 才能查国内的人民币价。货号和发售日期在 `attributes` 里。没搜到不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 关键词或货号，例如 空军一号、nike dunk low、DD1391-100，最多 120 个字 |
| `sort` | `default` / `sales` / `latest` / `price_asc` / `price_desc` | 否 | 排序：default 综合、sales 销量优先、latest 新发售在前、price_asc 价格从低到高、price_desc 价格从高到低，默认 `default` |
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
| `brand` | string \| null | 品牌 |
| `attributes` | {name, value}[] | 商品参数，例如 {"name": "材质", "value": "不锈钢"}；京东各规格里是这个规格的名字 |

## 什么时候扣费

成功取到数据一次 $0.0159。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=dewu.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/dewu/products/search?keyword=%E7%A9%BA%E5%86%9B%E4%B8%80%E5%8F%B7" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/dewu/products/search",
    params={"keyword": "空军一号"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/dewu/products/search?keyword=%E7%A9%BA%E5%86%9B%E4%B8%80%E5%8F%B7", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "dewu.products.search",
  "params": {
    "keyword": "空军一号"
  },
  "max_price": "0.0159"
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
        "id": "61043871",
        "platform": "dewu",
        "url": "https://kr.poizon.com/product/low-top-sneakers-61043871",
        "title": "Low-top Sneakers 1",
        "rating": null,
        "review_count": null,
        "sold_count": 1900,
        "category": "Sneakers",
        "shop": null,
        "country": "KR",
        "images": [
          "https://cdn-img.poizonapp.com/a.jpg"
        ],
        "price": {
          "amount": 93340,
          "original": null,
          "currency": "KRW"
        },
        "brand": "Brand",
        "attributes": [
          {
            "name": "Style code",
            "value": "AB1234-100"
          },
          {
            "name": "Release date",
            "value": "2018-02-01"
          }
        ]
      },
      {
        "id": "61043872",
        "platform": "dewu",
        "url": "https://kr.poizon.com/product/low-top-sneakers-61043872",
        "title": "Low-top Sneakers 2",
        "rating": null,
        "review_count": null,
        "sold_count": 1900,
        "category": "Sneakers",
        "shop": null,
        "country": "KR",
        "images": [
          "https://cdn-img.poizonapp.com/a.jpg"
        ],
        "price": {
          "amount": 93340,
          "original": null,
          "currency": "KRW"
        },
        "brand": "Brand",
        "attributes": [
          {
            "name": "Style code",
            "value": "AB1234-100"
          },
          {
            "name": "Release date",
            "value": "2018-02-01"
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
    "endpoint": "dewu.products.search",
    "platform": "dewu",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0159",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## 得物的其他接口

- [得物各尺码价格](https://feedmcp.com/zh/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [得物商品价格](https://feedmcp.com/zh/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025

## 常见问题

### 得物商品搜索接口多少钱？

成功取到数据一次 $0.0159。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

国内得物的商品编号（SPU）是商品链接 spuId= 后面的数字；也可以直接传商品链接或分享链接。商品搜索返回的是国际站编号，只能拿去查各尺码价格，那里会给出对应的 SPU。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `dewu.products.search`。

---

网页版: https://feedmcp.com/zh/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/dewu/products/search/](https://feedmcp.com/zh/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
