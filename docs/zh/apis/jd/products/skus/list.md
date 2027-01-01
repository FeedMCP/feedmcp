---
title: "京东商品各规格价格和库存 API：每条 $0.0038 | FeedMCP"
description: "一个京东商品的每个规格（SKU）各一条：规格名、价格、秒杀或补贴价、有没有货、库存、限购、配送时效、图片和店铺。按返回的规格数计费。 按返回的条数收费：每条 $0.0038，每次至少 $0.0038、最多 $0.076，扣了多少写在返回的 `meta.billing` 里（`items` 是条数）。空结果不收费。参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/jd/products/skus/list/"
---
[数据接口](../../../../apis.md) / [京东](../../../jd.md)


# 京东商品各规格价格和库存 API

一个京东商品的每个规格（SKU）各一条：规格名、价格、秒杀或补贴价、有没有货、库存、限购、配送时效、图片和店铺。按返回的规格数计费。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/jd/products/skus/list` |
| ID | `jd.products.skus.list` |
| 价格 | **$0.0038/条（每次 $0.0038–0.076）** |
| 返回 | 一页 商品对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 一般 20–45 秒，超时时间建议设 60 秒。一个规格一条，按返回的条数收费；规格比 `limit` 多时，`warnings` 会写明一共有几个。`attributes` 里是规格名。平台没给库存数时 `stock` 为 null，有没有货看 `in_stock`。`price.after_discount` 是秒杀价或百亿补贴价，比 `price.amount` 低时才有。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品 ID（item.jd.com/ 后面的数字）；传哪个规格的 ID，哪个规格就排第一 |
| `url` | string | <span class="nw">二选一</span> | 商品链接 |
| `limit` | integer | 否 | 最多取几个规格，默认 10，最多 20；按实际返回的规格数计费 |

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
| `price.after_discount` | number | 比 amount 更低的到手价：拼多多搜索是算上补贴和优惠券后的价，京东各规格是秒杀价或百亿补贴价，淘宝是券后价，阿里国际站是正在进行的促销价 |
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
| `in_stock` | boolean \| null | 是否有货 |
| `stock` | number \| null | 总库存；京东各规格是这个规格的库存，亚马逊是默认卖家剩下的件数 |
| `purchase_limit` | number \| null | 每人最多买几件；没有限购时是 null |
| `shop.self_operated` | boolean | 是否平台自营（只有京东） |
| `tags` | string[] | 促销、服务或商品标签 |
| `attributes` | {name, value}[] | 商品参数，例如 {"name": "材质", "value": "不锈钢"}；京东各规格里是这个规格的名字 |
| `shipping` | {fee, from, text} | 运费、发货地和说明；fee 为 0 是包邮 |

## 什么时候扣费

按返回的条数收费：每条 $0.0038，每次至少 $0.0038、最多 $0.076，扣了多少写在返回的 `meta.billing` 里（`items` 是条数）。空结果不收费。参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=jd.products.skus.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/jd/products/skus/list?id=100428822668" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/jd/products/skus/list",
    params={"id": "100428822668"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/jd/products/skus/list?id=100428822668", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "jd.products.skus.list",
  "params": {
    "id": "100428822668"
  },
  "max_price": "0.076"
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
        "id": "100428822668",
        "platform": "jd",
        "url": "https://item.jd.com/100428822668.html",
        "title": "保温杯 500ml 1",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "1000004123",
          "name": "某某京东自营旗舰店",
          "self_operated": true
        },
        "country": "CN",
        "images": [
          "https://img14.360buyimg.com/a.jpg"
        ],
        "price": {
          "amount": 169,
          "original": null,
          "currency": "CNY"
        },
        "brand": "某某",
        "in_stock": true,
        "stock": null,
        "purchase_limit": 5,
        "attributes": [
          {
            "name": "颜色",
            "value": "灰色"
          },
          {
            "name": "容量",
            "value": "500ml"
          }
        ],
        "tags": [],
        "shipping": {
          "fee": null,
          "from": null,
          "text": "预计明天送达"
        }
      },
      {
        "id": "100428822669",
        "platform": "jd",
        "url": "https://item.jd.com/100428822669.html",
        "title": "保温杯 500ml 2",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "1000004123",
          "name": "某某京东自营旗舰店",
          "self_operated": true
        },
        "country": "CN",
        "images": [
          "https://img14.360buyimg.com/a.jpg"
        ],
        "price": {
          "amount": 169,
          "original": null,
          "currency": "CNY"
        },
        "brand": "某某",
        "in_stock": true,
        "stock": null,
        "purchase_limit": 5,
        "attributes": [
          {
            "name": "颜色",
            "value": "白色"
          },
          {
            "name": "容量",
            "value": "500ml"
          }
        ],
        "tags": [],
        "shipping": {
          "fee": null,
          "from": null,
          "text": "预计明天送达"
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
    "endpoint": "jd.products.skus.list",
    "platform": "jd",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0076",
      "currency": "USD",
      "balance": "9.99",
      "unit": "item",
      "items": 2,
      "price_per_item": "0.0038"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## 京东的其他接口

- [京东商品搜索](https://feedmcp.com/zh/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [京东商品详情](https://feedmcp.com/zh/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.01
- [京东商品评价](https://feedmcp.com/zh/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [京东店铺的商品](https://feedmcp.com/zh/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0079
- [京东商品详情图](https://feedmcp.com/zh/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025

## 常见问题

### 京东商品各规格价格和库存接口多少钱？

按返回的条数收费：每条 $0.0038，每次至少 $0.0038、最多 $0.076，扣了多少写在返回的 `meta.billing` 里（`items` 是条数）。空结果不收费。参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 item.jd.com/ 后面的数字；也可以直接传商品链接。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页，每页最多 20 条。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `jd.products.skus.list`。

---

网页版: https://feedmcp.com/zh/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/jd/products/skus/list/](https://feedmcp.com/zh/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
