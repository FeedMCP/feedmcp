---
title: "淘宝商品搜索 API：每次 $0.0209 | FeedMCP"
description: "按关键词搜淘宝和天猫商品：标题、券后价、划线价、店铺、发货地、是不是天猫、是否包邮和主图，每页约 20 个，最多 50 页。价格多是推广渠道的券后价，常比商品页低；要页面价，拿 id 查淘宝商品详情。 成功取到数据一次 $0.0209。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/taobao/products/search/"
---
[数据接口](../../../apis.md) / [淘宝](../../taobao.md)


# 淘宝商品搜索 API

按关键词搜淘宝和天猫商品：标题、券后价、划线价、店铺、发货地、是不是天猫、是否包邮和主图，每页约 20 个，最多 50 页。价格多是推广渠道的券后价，常比商品页低；要页面价，拿 id 查淘宝商品详情。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/taobao/products/search` |
| ID | `taobao.products.search` |
| 价格 | **$0.0209** / 次 |
| 返回 | 一页 商品对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 多数商品给的是推广渠道的券后价（`price.basis` 是 promotion），常比商品页低很多，拿来比价前先用[淘宝商品详情](https://feedmcp.com/zh/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)核对一次。没有销量和评分，也不支持按价格筛选和排序。`tags` 里的「天猫」「包邮」是这个商品的标记。每页约 20 个，最多 50 页；没搜到不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词 |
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
| `price.basis` | string \| null | amount 是哪种价（只有淘宝搜索）：promotion 推广渠道的券后价，page 商品页价，list 只拿到划线价，这时 amount 是 null |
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
| `rank` | number | 在列表里的名次，翻页后接着往下数 |
| `tags` | string[] | 促销、服务或商品标签 |

## 什么时候扣费

成功取到数据一次 $0.0209。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=taobao.products.search&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/taobao/products/search?keyword=%E8%93%9D%E7%89%99%E8%80%B3%E6%9C%BA" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/taobao/products/search",
    params={"keyword": "蓝牙耳机"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/taobao/products/search?keyword=%E8%93%9D%E7%89%99%E8%80%B3%E6%9C%BA", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "taobao.products.search",
  "params": {
    "keyword": "蓝牙耳机"
  },
  "max_price": "0.0209"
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
        "id": "1074398024201",
        "platform": "taobao",
        "url": "https://item.taobao.com/item.htm?id=1074398024201",
        "title": "无线蓝牙耳机 长续航 1",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": null,
          "name": "某某旗舰店"
        },
        "country": "CN",
        "images": [
          "https://img.alicdn.com/bao/uploaded/a.jpg"
        ],
        "price": {
          "amount": 45.9,
          "original": 79.9,
          "currency": "CNY",
          "basis": "promotion"
        },
        "location": "广东 东莞",
        "rank": 1,
        "tags": [
          "天猫",
          "包邮"
        ]
      },
      {
        "id": "1074398024202",
        "platform": "taobao",
        "url": "https://item.taobao.com/item.htm?id=1074398024202",
        "title": "无线蓝牙耳机 长续航 2",
        "rating": null,
        "review_count": null,
        "sold_count": null,
        "category": null,
        "shop": {
          "id": null,
          "name": "某某旗舰店"
        },
        "country": "CN",
        "images": [
          "https://img.alicdn.com/bao/uploaded/a.jpg"
        ],
        "price": {
          "amount": 45.9,
          "original": 79.9,
          "currency": "CNY",
          "basis": "promotion"
        },
        "location": "广东 东莞",
        "rank": 2,
        "tags": [
          "天猫",
          "包邮"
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
    "endpoint": "taobao.products.search",
    "platform": "taobao",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0209",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## 淘宝的其他接口

- [淘宝商品详情](https://feedmcp.com/zh/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.007

## 常见问题

### 淘宝商品搜索接口多少钱？

成功取到数据一次 $0.0209。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

商品 ID 是淘宝或天猫商品链接里 id= 后面的数字；也可以直接传商品链接或 e.tb.cn 分享链接。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `taobao.products.search`。

---

网页版: https://feedmcp.com/zh/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/taobao/products/search/](https://feedmcp.com/zh/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
