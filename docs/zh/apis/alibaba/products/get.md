---
title: "阿里国际站商品详情 API：每次 $0.003 | FeedMCP"
description: "一个阿里国际站商品的标题、描述、价格区间、阶梯价、起订量、销量、规格、参数、认证、图片、视频和发货国家，以及供应商的年限、评分、评价数和准时交货率。 成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/alibaba/products/get/"
---
[数据接口](../../../apis.md) / [阿里国际站](../../alibaba.md)


# 阿里国际站商品详情 API

一个阿里国际站商品的标题、描述、价格区间、阶梯价、起订量、销量、规格、参数、认证、图片、视频和发货国家，以及供应商的年限、评分、评价数和准时交货率。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/alibaba/products/get` |
| ID | `alibaba.products.get` |
| 价格 | **$0.003** / 次 |
| 返回 | 一个 商品对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 平台多半只按数量标价，不给每个规格单独的价格，这时看 `price_tiers` 和 `options`，`variants` 是空的。`tags` 里是供应商标识和商品认证。不返回联系方式。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品 ID（链接末尾 .html 前面的数字） |
| `url` | string | <span class="nw">二选一</span> | 商品链接（alibaba.com/product-detail/…） |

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
| `min_order / unit` | number / string | 起订量和计量单位（1688 和阿里国际站） |
| `price_tiers` | {min, max, price}[] | 按数量的阶梯价，max 为 null 是「以上」（阿里国际站和 1688 工厂商品） |
| `shop.url` | string | 店铺或卖家主页链接 |
| `shop.years` | number | 供应商开店年数（1688 搜索和阿里国际站） |
| `shop.review_count` | number | 店铺或卖家收到的评价数 |
| `shop.country` | string | 店铺或供应商所在国家 |
| `shop.on_time_rate` | number | 供应商准时交货率，0–1（只有阿里国际站详情） |
| `posted_at` | string \| null | 发布或上架时间 |
| `tags` | string[] | 促销、服务或商品标签 |
| `options` | {name, values}[] | 可选规格（抖音、得物、Etsy、Shopee 和阿里国际站，不分规格给价格） |
| `attributes` | {name, value}[] | 商品参数，例如 {"name": "材质", "value": "不锈钢"}；京东各规格里是这个规格的名字 |
| `detail_images` | string[] | 详情页里的长图 |
| `videos` | string[] | 商品视频链接（Temu、Shopee、速卖通和阿里国际站的商品详情） |
| `shipping` | {fee, from, text} | 运费、发货地和说明；fee 为 0 是包邮 |

## 什么时候扣费

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=alibaba.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/alibaba/products/get?id=1601228554529" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/alibaba/products/get",
    params={"id": "1601228554529"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/alibaba/products/get?id=1601228554529", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "alibaba.products.get",
  "params": {
    "id": "1601228554529"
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
    "item": {
      "id": "1601228554529",
      "platform": "alibaba",
      "url": "https://www.alibaba.com/product-detail/Yoga-Mat_1601228554529.html",
      "title": "Custom yoga mat",
      "rating": 4.8,
      "review_count": 12,
      "sold_count": 1507,
      "category": "Yoga Mats",
      "shop": {
        "id": "trailoutfitters",
        "name": "Trail Outfitters Co., Ltd.",
        "url": "https://trailoutfitters.en.alibaba.com/",
        "years": 6,
        "rating": 4.4,
        "review_count": 144,
        "country": "CN",
        "on_time_rate": 0.922
      },
      "country": null,
      "images": [
        "https://sc04.alicdn.com/kf/a.png"
      ],
      "description": "Non-slip TPE yoga mat, custom logo accepted.",
      "price": {
        "amount": 1.2,
        "original": null,
        "currency": "USD",
        "max": 1.8
      },
      "price_tiers": [
        {
          "min": 50,
          "max": 499,
          "price": 1.8
        },
        {
          "min": 500,
          "max": null,
          "price": 1.2
        }
      ],
      "min_order": 50,
      "unit": "piece",
      "stock": null,
      "options": [
        {
          "name": "Color",
          "values": [
            "Black",
            "Blue"
          ]
        }
      ],
      "variants": [],
      "attributes": [
        {
          "name": "Material",
          "value": "TPE"
        }
      ],
      "detail_images": [
        "https://sc04.alicdn.com/kf/b.png"
      ],
      "videos": [
        "https://gv.videocdn.alibaba.com/a.mp4"
      ],
      "posted_at": "2026-08-13T00:00:00.000Z",
      "tags": [
        "Verified supplier",
        "Gold supplier",
        "CE"
      ],
      "shipping": {
        "fee": null,
        "from": "CN",
        "text": "FOB"
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "alibaba.products.get",
    "platform": "alibaba",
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

## 阿里国际站的其他接口

- [阿里国际站商品搜索](https://feedmcp.com/zh/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### 阿里国际站商品详情接口多少钱？

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接末尾 .html 前面的数字；也可以直接传商品链接。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `alibaba.products.get`。

---

网页版: https://feedmcp.com/zh/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/alibaba/products/get/](https://feedmcp.com/zh/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
