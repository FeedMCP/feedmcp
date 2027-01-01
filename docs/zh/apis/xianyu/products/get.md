---
title: "闲鱼商品详情 API：每次 $0.025 | FeedMCP"
description: "一个闲鱼商品的标题、描述、价格、成色、是否已卖出、想要、浏览和收藏人数、所在地、运费、发布时间、图片、参数，以及卖家在售和已卖出的件数。 成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/xianyu/products/get/"
---
[数据接口](../../../apis.md) / [闲鱼](../../xianyu.md)


# 闲鱼商品详情 API

一个闲鱼商品的标题、描述、价格、成色、是否已卖出、想要、浏览和收藏人数、所在地、运费、发布时间、图片、参数，以及卖家在售和已卖出的件数。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/xianyu/products/get` |
| ID | `xianyu.products.get` |
| 价格 | **$0.025** / 次 |
| 返回 | 一个 商品对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `price.amount` 是卖家标的价，平台打折后页面上可能更低。卖家昵称是闲鱼打码后的。已删除的商品取不到，返回「对象不存在」或平台错误，都不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品 ID（goofish.com/item?id= 后面的数字） |
| `url` | string | <span class="nw">二选一</span> | 商品链接（goofish.com/item?id=…） |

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
| `stock` | number \| null | 总库存；京东各规格是这个规格的库存，亚马逊是默认卖家剩下的件数 |
| `shop.url` | string | 店铺或卖家主页链接 |
| `shop.products` | number | 店铺或卖家在售的件数 |
| `condition` | string \| null | 成色，平台上的原文 |
| `sold` | boolean \| null | 是否已经卖出 |
| `location` | string \| null | 商品所在地 |
| `posted_at` | string \| null | 发布或上架时间 |
| `want_count` | number \| null | 想要的人数（只有闲鱼） |
| `view_count / collect_count` | number \| null | 浏览数和收藏数（只有闲鱼商品详情） |
| `attributes` | {name, value}[] | 商品参数，例如 {"name": "材质", "value": "不锈钢"}；京东各规格里是这个规格的名字 |
| `shipping` | {fee, from, text} | 运费、发货地和说明；fee 为 0 是包邮 |

## 什么时候扣费

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=xianyu.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/xianyu/products/get?id=1109822467400" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/xianyu/products/get",
    params={"id": "1109822467400"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/xianyu/products/get?id=1109822467400", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "xianyu.products.get",
  "params": {
    "id": "1109822467400"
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
      "id": "1109822467400",
      "platform": "xianyu",
      "url": "https://www.goofish.com/item?id=1109822467400",
      "title": "露营炉具，用过两次",
      "rating": null,
      "review_count": null,
      "sold_count": null,
      "category": null,
      "shop": {
        "id": "2200000000001",
        "name": "露***王",
        "url": "https://www.goofish.com/personal?userId=2200000000001",
        "products": 17,
        "sold_count": 74
      },
      "country": "CN",
      "images": [
        "https://img.alicdn.com/bao/uploaded/a.jpg"
      ],
      "description": "去年买的，功能正常，配件齐全。",
      "price": {
        "amount": 158,
        "original": null,
        "currency": "CNY"
      },
      "condition": "几乎全新",
      "sold": false,
      "stock": 1,
      "location": "武汉",
      "posted_at": "2026-12-28T05:16:47.000Z",
      "want_count": 9,
      "view_count": 224,
      "collect_count": 2,
      "shipping": {
        "fee": 0,
        "from": "武汉",
        "text": null
      },
      "variants": [],
      "attributes": [
        {
          "name": "分类",
          "value": "炉具"
        }
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "xianyu.products.get",
    "platform": "xianyu",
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

## 闲鱼的其他接口

- [闲鱼商品搜索](https://feedmcp.com/zh/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [闲鱼卖家在售商品](https://feedmcp.com/zh/apis/xianyu/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [闲鱼热搜词](https://feedmcp.com/zh/apis/xianyu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003

## 常见问题

### 闲鱼商品详情接口多少钱？

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 goofish.com/item?id= 后面的数字；也可以直接传商品链接。卖家 ID 是商品结果里的 shop.id。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `xianyu.products.get`。

---

网页版: https://feedmcp.com/zh/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/xianyu/products/get/](https://feedmcp.com/zh/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
