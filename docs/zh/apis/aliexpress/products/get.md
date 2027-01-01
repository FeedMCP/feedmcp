---
title: "速卖通商品详情 API：每次 $0.006 | FeedMCP"
description: "一个速卖通商品的标题、描述、价格、原价、评分、评价数、销量、各规格的价格和库存、运费和发货地、参数、图片、视频和店铺，可选送到哪个国家、用哪种币。 成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/aliexpress/products/get/"
---
[数据接口](../../../apis.md) / [速卖通](../../aliexpress.md)


# 速卖通商品详情 API

一个速卖通商品的标题、描述、价格、原价、评分、评价数、销量、各规格的价格和库存、运费和发货地、参数、图片、视频和店铺，可选送到哪个国家、用哪种币。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/aliexpress/products/get` |
| ID | `aliexpress.products.get` |
| 价格 | **$0.006** / 次 |
| 返回 | 一个 商品对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 一般 10–30 秒，慢的时候要 45 秒，超时时间建议设 60 秒。`country` 是这次价格和运费对应的送达国家；取不到你要的国家时会换成别的国家，并在 `warnings` 里说明。`sold_count` 是平台显示的约数。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品 ID（/item/ 后面的数字） |
| `url` | string | <span class="nw">二选一</span> | 商品链接 |
| `country` | `US` / `GB` / `DE` / `FR` / `ES` / `IT` / `NL` / `PL` / `BR` / `MX` / `CL` / `CA` / `AU` / `JP` / `KR` / `SA` / `AE` / `IL` / `TR` | 否 | 送到哪个国家，默认 US；价格、库存和运费按它算，默认 `US` |
| `currency` | `USD` / `EUR` / `GBP` / `BRL` / `MXN` / `CAD` / `AUD` / `JPY` / `KRW` / `PLN` | 否 | 价格用哪种币显示，默认 USD，默认 `USD` |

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
| `variants[].image` | string \| null | 这个规格的图片 |
| `stock` | number \| null | 总库存；京东各规格是这个规格的库存，亚马逊是默认卖家剩下的件数 |
| `shop.url` | string | 店铺或卖家主页链接 |
| `shop.good_rate` | number | 店铺或卖家好评率，0–1（eBay、速卖通详情和亚马逊报价） |
| `shop.country` | string | 店铺或供应商所在国家 |
| `attributes` | {name, value}[] | 商品参数，例如 {"name": "材质", "value": "不锈钢"}；京东各规格里是这个规格的名字 |
| `detail_images` | string[] | 详情页里的长图 |
| `videos` | string[] | 商品视频链接（Temu、Shopee、速卖通和阿里国际站的商品详情） |
| `shipping` | {fee, from, text} | 运费、发货地和说明；fee 为 0 是包邮 |

## 什么时候扣费

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=aliexpress.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/aliexpress/products/get?id=1005008148860952" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/aliexpress/products/get",
    params={"id": "1005008148860952"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/aliexpress/products/get?id=1005008148860952", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "aliexpress.products.get",
  "params": {
    "id": "1005008148860952"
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
    "item": {
      "id": "1005008148860952",
      "platform": "aliexpress",
      "url": "https://www.aliexpress.com/item/1005008148860952.html",
      "title": "Wireless earbuds",
      "rating": 4.4,
      "review_count": 14440,
      "sold_count": 10000,
      "category": null,
      "shop": {
        "id": "1102790104",
        "name": "Trail Outfitters Store",
        "url": "https://www.aliexpress.com/store/1102790104",
        "rating": null,
        "good_rate": 0.929,
        "country": "China"
      },
      "country": "US",
      "images": [
        "https://ae-pic-a1.aliexpress-media.com/kf/a.jpg"
      ],
      "description": "Bluetooth earbuds with charging case.",
      "price": {
        "amount": 4.09,
        "original": 8.89,
        "currency": "USD",
        "max": 5.29
      },
      "stock": 890,
      "variants": [
        {
          "id": "12000043996448083",
          "options": {
            "Color": "black"
          },
          "price": 4.09,
          "original": 8.89,
          "stock": 890,
          "in_stock": true,
          "image": "https://ae-pic-a1.aliexpress-media.com/kf/b.jpg"
        }
      ],
      "attributes": [
        {
          "name": "Material",
          "value": "ABS"
        }
      ],
      "detail_images": [
        "https://ae-pic-a1.aliexpress-media.com/kf/c.jpg"
      ],
      "videos": [
        "https://video.aliexpress-media.com/a.mp4"
      ],
      "shipping": {
        "fee": 1.99,
        "from": "China",
        "text": "AliExpress Selection Standard Shipping, 8–15 days"
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "aliexpress.products.get",
    "platform": "aliexpress",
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

## 速卖通的其他接口

- [速卖通商品搜索](https://feedmcp.com/zh/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [速卖通商品评价](https://feedmcp.com/zh/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### 速卖通商品详情接口多少钱？

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 /item/ 后面的数字；也可以直接传商品链接。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `aliexpress.products.get`。

---

网页版: https://feedmcp.com/zh/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/aliexpress/products/get/](https://feedmcp.com/zh/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
