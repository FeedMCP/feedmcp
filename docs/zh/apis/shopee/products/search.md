---
title: "Shopee 商品搜索 API：每次 $0.0099 | FeedMCP"
description: "按关键词搜 Shopee 商品：标题、价格、主图和发货地，支持新加坡、马来西亚、泰国、菲律宾、越南、印尼、台湾和巴西 8 个站，可按价格区间筛选和排序，一次给前 20 个。销量和评分多数站没有，巴西站有。 成功取到数据一次 $0.0099。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/shopee/products/search/"
---
[数据接口](../../../apis.md) / [Shopee](../../shopee.md)


# Shopee 商品搜索 API

按关键词搜 Shopee 商品：标题、价格、主图和发货地，支持新加坡、马来西亚、泰国、菲律宾、越南、印尼、台湾和巴西 8 个站，可按价格区间筛选和排序，一次给前 20 个。销量和评分多数站没有，巴西站有。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/shopee/products/search` |
| ID | `shopee.products.search` |
| 价格 | **$0.0099** / 次 |
| 返回 | 一页 商品对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 一般 10–35 秒，超时时间建议设 60 秒。一次给前 20 个，没有下一页；想要更多就换关键词、换排序或分价格区间搜。价格是该国家站的币种。销量和评分目前只有巴西站有；店铺名要用[商品资料](https://feedmcp.com/zh/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)查。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 关键词，用当地语言结果更多 |
| `country` | `SG` / `MY` / `TH` / `PH` / `VN` / `ID` / `TW` / `BR` | 否 | Shopee 国家站，默认 SG（新加坡），默认 `SG` |
| `sort` | `default` / `sales` / `latest` / `price_asc` / `price_desc` | 否 | 排序：default 综合、sales 销量优先、latest 最新、price_asc 价格从低到高、price_desc 价格从高到低，默认 `default` |
| `min_price` | integer | 否 | 最低价（该国家站的币种） |
| `max_price` | integer | 否 | 最高价（该国家站的币种） |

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
| `location` | string \| null | 商品所在地 |

## 什么时候扣费

成功取到数据一次 $0.0099。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=shopee.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/shopee/products/search?keyword=water+bottle" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/shopee/products/search",
    params={"keyword": "water bottle"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/shopee/products/search?keyword=water+bottle", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "shopee.products.search",
  "params": {
    "keyword": "water bottle"
  },
  "max_price": "0.0099"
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
        "id": "365724912.932946033",
        "platform": "shopee",
        "url": "https://shopee.sg/product/365724912/932946033",
        "title": "Water bottle 1",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "365724912",
          "name": null
        },
        "country": "SG",
        "images": [
          "https://down-sg.img.susercontent.com/file/a"
        ],
        "price": {
          "amount": 10,
          "original": null,
          "currency": "SGD"
        },
        "location": "Overseas"
      },
      {
        "id": "365724912.932946034",
        "platform": "shopee",
        "url": "https://shopee.sg/product/365724912/932946034",
        "title": "Water bottle 2",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": "365724912",
          "name": null
        },
        "country": "SG",
        "images": [
          "https://down-sg.img.susercontent.com/file/a"
        ],
        "price": {
          "amount": 10,
          "original": null,
          "currency": "SGD"
        },
        "location": "Overseas"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "shopee.products.search",
    "platform": "shopee",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0099",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## Shopee的其他接口

- [Shopee 商品资料和规格](https://feedmcp.com/zh/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Shopee 商品评价](https://feedmcp.com/zh/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0203

## 常见问题

### Shopee 商品搜索接口多少钱？

成功取到数据一次 $0.0099。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 写成「店铺 ID.商品 ID」，例如 365724912.9329460325，就是搜索结果里的 id，要和 country 一起传；直接传商品链接更省事，国家站以链接为准。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `shopee.products.search`。

---

网页版: https://feedmcp.com/zh/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/shopee/products/search/](https://feedmcp.com/zh/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
