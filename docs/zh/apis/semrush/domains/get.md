---
title: "Semrush 网站概况 API：每次 $0.0124 | FeedMCP"
description: "一个网站的 Semrush 数据：权威分、每月自然流量和排名词数、流量值多少广告费、付费流量、外链、有多少个网站链接过来、在 AI 回答里的可见度，以及带来最多流量的 10 个词，可选国家。 查成一次 $0.0124，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/semrush/domains/get/"
---
[数据接口](../../../apis.md) / [Semrush](../../semrush.md)


# Semrush 网站概况 API

一个网站的 Semrush 数据：权威分、每月自然流量和排名词数、流量值多少广告费、付费流量、外链、有多少个网站链接过来、在 AI 回答里的可见度，以及带来最多流量的 10 个词，可选国家。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/semrush/domains/get` |
| ID | `semrush.domains.get` |
| 价格 | **$0.0124** / 次 |
| 返回 | 一个 网站对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 流量和排名词是 `country` 这一个国家的，外链和权威分是全球的。数字是估算，和 Ahrefs、Similarweb 对不上。一般 6–20 秒，超时时间建议设 60 秒。没有数据也算一次调用，照常收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `domain` | string | 是 | 网站主域名，例如 nike.com，传这个网站的链接也行；不要传子域名 |
| `country` | string | 否 | 哪个国家或地区的 Google 数据，两位大写国家代码，支持 100 个，不含中国大陆，默认 `US` |

## 返回字段

`data.item` 是一个「网站」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 域名，可以直接传给其他查网站的接口 |
| `platform` | string | 数据来自哪里：similarweb、ahrefs、semrush、seo |
| `url` | string | 网站链接 |
| `country` | string \| null | 流量和排名词是哪个国家的 |
| `metrics.authority_score` | number \| null | Semrush 权威分，0–100 |
| `metrics.monthly_traffic` | number \| null | 每月自然搜索流量（估算） |
| `metrics.keywords` | number \| null | 在 Google 上有排名的关键词数 |
| `metrics.traffic_value_usd` | number \| null | 这些自然流量用广告来买每月大约多少美元 |
| `metrics.paid_traffic / paid_keywords / paid_traffic_cost_usd` | number \| null | 每月搜索广告流量、投了多少个词、大约花多少美元 |
| `metrics.backlinks` | number \| null | 外链数 |
| `metrics.dofollow_backlinks / nofollow_backlinks` | number \| null | dofollow 和 nofollow 的外链各多少 |
| `metrics.referring_domains` | number \| null | 有多少个网站链接过来 |
| `metrics.ai_visibility` | number \| null | 在 AI 回答里的可见度，0–100 |
| `top_country` | string \| null | 自然流量最多的国家 |
| `top_rankings` | object[] | 带来最多流量的词，最多 10 个：keyword、position 排第几、url、volume、monthly_traffic、difficulty、cpc_usd、intents |

## 什么时候扣费

查成一次 $0.0124，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=semrush.domains.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/semrush/domains/get?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/semrush/domains/get",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/semrush/domains/get?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "semrush.domains.get",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.0124"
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
      "id": "example.com",
      "platform": "semrush",
      "url": "https://example.com",
      "country": "US",
      "top_country": "US",
      "metrics": {
        "authority_score": 55,
        "monthly_traffic": 98000,
        "keywords": 12000,
        "traffic_value_usd": 41000,
        "paid_traffic": 1200,
        "paid_keywords": 40,
        "paid_traffic_cost_usd": 900,
        "backlinks": 52000,
        "dofollow_backlinks": 40000,
        "nofollow_backlinks": 12000,
        "referring_domains": 3400,
        "ai_visibility": 21
      },
      "top_rankings": [
        {
          "keyword": "hiking backpack",
          "position": 2,
          "url": "https://example.com/backpacks",
          "volume": 40000,
          "monthly_traffic": 5200,
          "difficulty": 48,
          "cpc_usd": 0.9,
          "intents": [
            "commercial"
          ]
        }
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "semrush.domains.get",
    "platform": "semrush",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0124",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## Semrush的其他接口

- [Semrush 关键词数据](https://feedmcp.com/zh/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0124

## 常见问题

### Semrush 网站概况接口多少钱？

查成一次 $0.0124，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

查网站传主域名，例如 nike.com；查关键词传关键词，用 country 选国家。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `semrush.domains.get`。

---

网页版: https://feedmcp.com/zh/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/semrush/domains/get/](https://feedmcp.com/zh/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
