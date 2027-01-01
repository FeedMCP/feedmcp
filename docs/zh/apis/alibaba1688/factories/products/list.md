---
title: "1688 工厂的商品 API：每次 $0.0079 | FeedMCP"
description: "一家 1688 工厂在卖的商品：标题、价格、按数量的阶梯价、起订量、近一年销量、上架时间、特点标签和主图，每页 20 个，最多 10 页。 成功取到数据一次 $0.0079。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/"
---
[数据接口](../../../../apis.md) / [1688](../../../alibaba1688.md)


# 1688 工厂的商品 API

一家 1688 工厂在卖的商品：标题、价格、按数量的阶梯价、起订量、近一年销量、上架时间、特点标签和主图，每页 20 个，最多 10 页。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/alibaba1688/factories/products/list` |
| ID | `alibaba1688.factories.products.list` |
| 价格 | **$0.0079** / 次 |
| 返回 | 一页 商品对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 每页 20 个，最多 10 页。`sold_count` 是近一年的销量，`price_tiers` 是按数量的阶梯价，个别商品没有。工厂编号从[1688 找工厂](https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)拿。想要一页更多商品、按销量或价格排序，用[1688 店铺的商品](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 工厂的会员编号（1688 工厂搜索返回的 id，一般以 b2b- 开头） |
| `url` | string | <span class="nw">二选一</span> | 带 memberId= 的店铺链接 |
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
| `min_order / unit` | number / string | 起订量和计量单位（1688 和阿里国际站） |
| `price_tiers` | {min, max, price}[] | 按数量的阶梯价，max 为 null 是「以上」（阿里国际站和 1688 工厂商品） |
| `posted_at` | string \| null | 发布或上架时间 |
| `rank` | number | 在列表里的名次，翻页后接着往下数 |
| `tags` | string[] | 促销、服务或商品标签 |

## 什么时候扣费

成功取到数据一次 $0.0079。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=alibaba1688.factories.products.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/alibaba1688/factories/products/list?id=b2b-221305055870519f50" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/alibaba1688/factories/products/list",
    params={"id": "b2b-221305055870519f50"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/alibaba1688/factories/products/list?id=b2b-221305055870519f50", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "alibaba1688.factories.products.list",
  "params": {
    "id": "b2b-221305055870519f50"
  },
  "max_price": "0.0079"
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
        "id": "1066864716211",
        "platform": "alibaba1688",
        "url": "https://detail.1688.com/offer/1066864716211.html",
        "title": "蓝牙耳机 挂耳式 1",
        "rating": null,
        "review_count": null,
        "sold_count": 40,
        "category": null,
        "shop": {
          "id": "b2b-221305055870519f50",
          "name": null
        },
        "country": "CN",
        "images": [
          "https://cbu01.alicdn.com/img/ibank/a.jpg"
        ],
        "price": {
          "amount": 28,
          "original": null,
          "currency": "CNY"
        },
        "min_order": 2,
        "unit": "套",
        "posted_at": "2026-07-11T04:05:13.000Z",
        "rank": 1,
        "price_tiers": [
          {
            "min": 2,
            "max": null,
            "price": 28
          },
          {
            "min": 1000,
            "max": null,
            "price": 27
          }
        ],
        "tags": [
          "降噪"
        ]
      },
      {
        "id": "1066864716212",
        "platform": "alibaba1688",
        "url": "https://detail.1688.com/offer/1066864716212.html",
        "title": "蓝牙耳机 挂耳式 2",
        "rating": null,
        "review_count": null,
        "sold_count": 40,
        "category": null,
        "shop": {
          "id": "b2b-221305055870519f50",
          "name": null
        },
        "country": "CN",
        "images": [
          "https://cbu01.alicdn.com/img/ibank/a.jpg"
        ],
        "price": {
          "amount": 28,
          "original": null,
          "currency": "CNY"
        },
        "min_order": 2,
        "unit": "套",
        "posted_at": "2026-07-11T04:05:13.000Z",
        "rank": 2,
        "price_tiers": [
          {
            "min": 2,
            "max": null,
            "price": 28
          },
          {
            "min": 1000,
            "max": null,
            "price": 27
          }
        ],
        "tags": [
          "降噪"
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
    "endpoint": "alibaba1688.factories.products.list",
    "platform": "alibaba1688",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0079",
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
- [1688 以图搜货](https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 店铺资料](https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [1688 店铺的商品](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 工厂搜索](https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [1688 工厂档案](https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### 1688 工厂的商品接口多少钱？

成功取到数据一次 $0.0079。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 /offer/ 后面的数字；也可以直接传商品链接。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `alibaba1688.factories.products.list`。

---

网页版: https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/](https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
