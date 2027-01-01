---
title: "得物商品价格 API：每次 $0.025 | FeedMCP"
description: "一件得物商品的最低价和最高价、官方发售价、货号、品牌、类目、全部尺码和图片，价格是国内得物的人民币价；不含各尺码的单独价格和库存。 成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/dewu/products/get/"
---
[数据接口](../../../apis.md) / [得物](../../dewu.md)


# 得物商品价格 API

一件得物商品的最低价和最高价、官方发售价、货号、品牌、类目、全部尺码和图片，价格是国内得物的人民币价；不含各尺码的单独价格和库存。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/dewu/products/get` |
| ID | `dewu.products.get` |
| 价格 | **$0.025** / 次 |
| 返回 | 一个 商品对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 价格是国内得物的人民币价。`price.amount` 是各尺码里的最低价，`price.max` 是最高价；`price.original` 是官方发售价，比最低价高时才有；`attributes` 里也会写发售价和货号。没有销量、评分和各尺码的库存。商品编号写错或价格暂时读不到时返回错误，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品编号（SPU，商品链接 spuId= 后面的数字） |
| `url` | string | <span class="nw">二选一</span> | 商品链接或分享链接（dewu.com、dw4.co） |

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
| `brand` | string \| null | 品牌 |
| `options` | {name, values}[] | 可选规格（抖音、得物、Etsy、Shopee 和阿里国际站，不分规格给价格） |
| `attributes` | {name, value}[] | 商品参数，例如 {"name": "材质", "value": "不锈钢"}；京东各规格里是这个规格的名字 |

## 什么时候扣费

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=dewu.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/dewu/products/get?id=1237613" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/dewu/products/get",
    params={"id": "1237613"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/dewu/products/get?id=1237613", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "dewu.products.get",
  "params": {
    "id": "1237613"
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
    "item": {
      "id": "1237613",
      "platform": "dewu",
      "url": "https://m.dewu.com/router/product/ProductDetail?spuId=1237613",
      "title": "低帮板鞋 黑白",
      "rating": null,
      "review_count": null,
      "sold_count": null,
      "category": "板鞋",
      "shop": null,
      "country": "CN",
      "images": [
        "https://cdn.poizon.com/pro-img/origin-img/a.jpg"
      ],
      "price": {
        "amount": 471,
        "original": 749,
        "currency": "CNY",
        "max": 874
      },
      "brand": "某某",
      "attributes": [
        {
          "name": "货号",
          "value": "AB1234-100"
        },
        {
          "name": "官方发售价",
          "value": "749"
        }
      ],
      "options": [
        {
          "name": "尺码",
          "values": [
            "39",
            "40",
            "41",
            "42"
          ]
        }
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "dewu.products.get",
    "platform": "dewu",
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

## 得物的其他接口

- [得物商品搜索](https://feedmcp.com/zh/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0159
- [得物各尺码价格](https://feedmcp.com/zh/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003

## 常见问题

### 得物商品价格接口多少钱？

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

国内得物的商品编号（SPU）是商品链接 spuId= 后面的数字；也可以直接传商品链接或分享链接。商品搜索返回的是国际站编号，只能拿去查各尺码价格，那里会给出对应的 SPU。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `dewu.products.get`。

---

网页版: https://feedmcp.com/zh/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/dewu/products/get/](https://feedmcp.com/zh/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
