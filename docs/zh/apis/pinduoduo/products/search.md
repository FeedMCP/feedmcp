---
title: "拼多多商品搜索 API：每次 $0.025 | FeedMCP"
description: "按关键词搜拼多多商品：标题、拼团价、券后到手价、销量、库存、店铺、标签和主图，可按销量或价格排序，每页 20 个，最多 10 页。 成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/pinduoduo/products/search/"
---
[数据接口](../../../apis.md) / [拼多多](../../pinduoduo.md)


# 拼多多商品搜索 API

按关键词搜拼多多商品：标题、拼团价、券后到手价、销量、库存、店铺、标签和主图，可按销量或价格排序，每页 20 个，最多 10 页。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/pinduoduo/products/search` |
| ID | `pinduoduo.products.search` |
| 价格 | **$0.025** / 次 |
| 返回 | 一页 商品对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `price.amount` 是拼团价，`price.after_discount` 是算上补贴和优惠券后页面显示的价。`sold_count` 是平台显示的约数（例如 44.6 万+）。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词，最多 80 个字 |
| `sort` | `default` / `sales` / `price_asc` / `price_desc` | 否 | 排序：default 综合、sales 销量优先、price_asc 价格从低到高、price_desc 价格从高到低，默认 `default` |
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
| `stock` | number \| null | 总库存；京东各规格是这个规格的库存，亚马逊是默认卖家剩下的件数 |
| `rank` | number | 在列表里的名次，翻页后接着往下数 |
| `tags` | string[] | 促销、服务或商品标签 |

## 什么时候扣费

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=pinduoduo.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/pinduoduo/products/search?keyword=%E4%BF%9D%E6%B8%A9%E6%9D%AF" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/pinduoduo/products/search",
    params={"keyword": "保温杯"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/pinduoduo/products/search?keyword=%E4%BF%9D%E6%B8%A9%E6%9D%AF", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "pinduoduo.products.search",
  "params": {
    "keyword": "保温杯"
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
    "items": [
      {
        "id": "979246730051",
        "platform": "pinduoduo",
        "url": "https://mobile.yangkeduo.com/goods.html?goods_id=979246730051",
        "title": "316 不锈钢保温杯 1",
        "rating": null,
        "review_count": null,
        "sold_count": 446000,
        "category": null,
        "shop": {
          "id": "506690483",
          "name": "小林户外专卖店"
        },
        "country": "CN",
        "images": [
          "https://img.pddpic.com/a.jpeg"
        ],
        "price": {
          "amount": 34.77,
          "original": null,
          "currency": "CNY",
          "after_discount": 29.47
        },
        "stock": 32448,
        "tags": [
          "正品险"
        ],
        "rank": 1
      },
      {
        "id": "979246730052",
        "platform": "pinduoduo",
        "url": "https://mobile.yangkeduo.com/goods.html?goods_id=979246730052",
        "title": "316 不锈钢保温杯 2",
        "rating": null,
        "review_count": null,
        "sold_count": 446000,
        "category": null,
        "shop": {
          "id": "506690483",
          "name": "小林户外专卖店"
        },
        "country": "CN",
        "images": [
          "https://img.pddpic.com/a.jpeg"
        ],
        "price": {
          "amount": 34.77,
          "original": null,
          "currency": "CNY",
          "after_discount": 29.47
        },
        "stock": 32448,
        "tags": [
          "正品险"
        ],
        "rank": 2
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "pinduoduo.products.search",
    "platform": "pinduoduo",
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

## 拼多多的其他接口

- [拼多多百亿补贴查询](https://feedmcp.com/zh/apis/pinduoduo/products/subsidy/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0093
- [拼多多店铺的商品](https://feedmcp.com/zh/apis/pinduoduo/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025

## 常见问题

### 拼多多商品搜索接口多少钱？

成功取到数据一次 $0.025。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接里 goods_id= 后面的数字；店铺 ID 是搜索结果里的 shop.id，也可以传带 mall_id= 的店铺链接。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `pinduoduo.products.search`。

---

网页版: https://feedmcp.com/zh/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/pinduoduo/products/search/](https://feedmcp.com/zh/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
