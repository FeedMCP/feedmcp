---
title: "京东商品详情 API：每次 $0.01 | FeedMCP"
description: "一个京东商品的标题、价格、品牌、是否有货、店铺、是不是京东自营、各规格的商品 ID 和图片、型号条码等参数，多数还带评价数、好评率和服务保障。 成功取到数据一次 $0.01。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/jd/products/get/"
---
[数据接口](../../../apis.md) / [京东](../../jd.md)


# 京东商品详情 API

一个京东商品的标题、价格、品牌、是否有货、店铺、是不是京东自营、各规格的商品 ID 和图片、型号条码等参数，多数还带评价数、好评率和服务保障。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/jd/products/get` |
| ID | `jd.products.get` |
| 价格 | **$0.01** / 次 |
| 返回 | 一个 商品对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 一般 10 秒左右，偶尔要 40 多秒，超时时间建议设 60 秒。`variants` 里每个规格都有自己的商品 ID，价格要用这个 ID 再查一次。评价数、好评率和服务保障偶尔会缺。预售商品的 `tags` 里有「预售」，`in_stock` 为 null，偶尔查不到售价。商品已下架时返回 404，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 商品 ID（item.jd.com/ 后面的数字） |
| `url` | string | <span class="nw">二选一</span> | 商品链接 |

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
| `good_rate` | number \| null | 好评率，0–1（京东搜索和详情、抖音商品搜索、快手带货榜） |
| `shop.url` | string | 店铺或卖家主页链接 |
| `shop.self_operated` | boolean | 是否平台自营（只有京东） |
| `posted_at` | string \| null | 发布或上架时间 |
| `tags` | string[] | 促销、服务或商品标签 |
| `attributes` | {name, value}[] | 商品参数，例如 {"name": "材质", "value": "不锈钢"}；京东各规格里是这个规格的名字 |
| `shipping` | {fee, from, text} | 运费、发货地和说明；fee 为 0 是包邮 |

## 什么时候扣费

成功取到数据一次 $0.01。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=jd.products.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/jd/products/get?id=100428822668" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/jd/products/get",
    params={"id": "100428822668"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/jd/products/get?id=100428822668", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "jd.products.get",
  "params": {
    "id": "100428822668"
  },
  "max_price": "0.01"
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
      "id": "100428822668",
      "platform": "jd",
      "url": "https://item.jd.com/100428822668.html",
      "title": "钛保温杯 500ml",
      "rating": null,
      "review_count": 200000,
      "sold_count": null,
      "category": "水具",
      "shop": {
        "id": "1000004123",
        "name": "某某京东自营旗舰店",
        "url": "https://mall.jd.com/index-1000004123.html",
        "self_operated": true
      },
      "country": "CN",
      "images": [
        "https://img14.360buyimg.com/n12/jfs/t1/a.jpg"
      ],
      "price": {
        "amount": 229,
        "original": null,
        "currency": "CNY"
      },
      "brand": "某某",
      "in_stock": true,
      "stock": null,
      "good_rate": 0.96,
      "variants": [
        {
          "id": "100086872399",
          "options": {
            "款式": "银色 500ml"
          },
          "price": null,
          "original": null,
          "stock": null,
          "image": "https://img14.360buyimg.com/n12/jfs/t1/b.jpg"
        }
      ],
      "attributes": [
        {
          "name": "型号",
          "value": "MB-500"
        },
        {
          "name": "款式",
          "value": "深空灰 500ml"
        },
        {
          "name": "条码",
          "value": "6900000000000"
        },
        {
          "name": "重量",
          "value": "0.4kg"
        },
        {
          "name": "质保",
          "value": "无质保"
        }
      ],
      "tags": [
        "7天价保",
        "破损包退换",
        "7天无理由退货（使用后不支持）"
      ],
      "shipping": {
        "fee": null,
        "from": null,
        "text": "满59元免基础运费"
      },
      "posted_at": "2026-10-22T01:57:11.000Z"
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "jd.products.get",
    "platform": "jd",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.01",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## 京东的其他接口

- [京东商品搜索](https://feedmcp.com/zh/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [京东商品各规格价格和库存](https://feedmcp.com/zh/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0038 per item ($0.0038–0.076 a call)
- [京东商品评价](https://feedmcp.com/zh/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [京东店铺的商品](https://feedmcp.com/zh/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0079
- [京东商品详情图](https://feedmcp.com/zh/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025

## 常见问题

### 京东商品详情接口多少钱？

成功取到数据一次 $0.01。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是商品链接 item.jd.com/ 后面的数字；也可以直接传商品链接。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `jd.products.get`。

---

网页版: https://feedmcp.com/zh/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/jd/products/get/](https://feedmcp.com/zh/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
