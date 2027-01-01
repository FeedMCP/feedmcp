---
title: "淘宝商品详情 API：每次 $0.007 | FeedMCP"
description: "一个淘宝或天猫商品的标题、页面价、各规格的价格和库存、主图和详情图、店铺名，页面上有时还有原价、券后价、销量、品牌、参数和发货地。 成功取到数据一次 $0.007。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/taobao/products/get/"
---
[数据接口](../../../apis.md) / [淘宝](../../taobao.md)


# 淘宝商品详情 API

一个淘宝或天猫商品的标题、页面价、各规格的价格和库存、主图和详情图、店铺名，页面上有时还有原价、券后价、销量、品牌、参数和发货地。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/taobao/products/get` |
| ID | `taobao.products.get` |
| 价格 | **$0.007** / 次 |
| 返回 | 一个 商品对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 一般 5–30 秒，超时时间建议设 60 秒。价格是商品页上公开显示的价，不含登录后才有的红包和会员价。淘宝对外显示的库存一般最多到 200，所以 200 可能是 200 件或更多。页面价偶尔读不到，这时不收费，过半小时再试。商品已下架时返回 404，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品 ID（商品链接里 id= 后面的数字） |
| `url` | string | <span class="nw">二选一</span> | 商品链接（item.taobao.com 或 detail.tmall.com）或 e.tb.cn 分享链接 |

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
| `variants[].image` | string \| null | 这个规格的图片 |
| `brand` | string \| null | 品牌 |
| `in_stock` | boolean \| null | 是否有货 |
| `stock` | number \| null | 总库存；京东各规格是这个规格的库存，亚马逊是默认卖家剩下的件数 |
| `shop.url` | string | 店铺或卖家主页链接 |
| `location` | string \| null | 商品所在地 |
| `attributes` | {name, value}[] | 商品参数，例如 {"name": "材质", "value": "不锈钢"}；京东各规格里是这个规格的名字 |
| `detail_images` | string[] | 详情页里的长图 |

## 什么时候扣费

成功取到数据一次 $0.007。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=taobao.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/taobao/products/get?id=1088354129594" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/taobao/products/get",
    params={"id": "1088354129594"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/taobao/products/get?id=1088354129594", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "taobao.products.get",
  "params": {
    "id": "1088354129594"
  },
  "max_price": "0.007"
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
      "id": "1088354129594",
      "platform": "taobao",
      "url": "https://item.taobao.com/item.htm?id=1088354129594",
      "title": "保温杯 大容量 便携",
      "rating": null,
      "review_count": null,
      "sold_count": null,
      "category": null,
      "shop": {
        "id": null,
        "name": "某某旗舰店",
        "url": null
      },
      "country": "CN",
      "images": [
        "https://img.alicdn.com/imgextra/a.jpg"
      ],
      "price": {
        "amount": 89.8,
        "original": null,
        "currency": "CNY",
        "max": 99.8
      },
      "stock": 400,
      "in_stock": true,
      "brand": null,
      "location": null,
      "variants": [
        {
          "id": "5900000000001",
          "options": {
            "颜色分类": "灰色",
            "容量": "550ML"
          },
          "price": 89.8,
          "original": null,
          "stock": 200,
          "in_stock": true,
          "image": "https://img.alicdn.com/imgextra/s1.jpg"
        },
        {
          "id": "5900000000002",
          "options": {
            "颜色分类": "白色",
            "容量": "750ML"
          },
          "price": 99.8,
          "original": null,
          "stock": 200,
          "in_stock": true,
          "image": null
        }
      ],
      "attributes": [],
      "detail_images": [
        "https://img.alicdn.com/imgextra/d1.jpg"
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "taobao.products.get",
    "platform": "taobao",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.007",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## 淘宝的其他接口

- [淘宝商品搜索](https://feedmcp.com/zh/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0209

## 常见问题

### 淘宝商品详情接口多少钱？

成功取到数据一次 $0.007。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是淘宝或天猫商品链接里 id= 后面的数字；也可以直接传商品链接或 e.tb.cn 分享链接。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `taobao.products.get`。

---

网页版: https://feedmcp.com/zh/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/taobao/products/get/](https://feedmcp.com/zh/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
