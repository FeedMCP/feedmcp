---
title: "Semrush 关键词数据 API：每次 $0.0124 | FeedMCP"
description: "一个关键词在 Semrush 上的月搜索量、难度、每次点击的广告价、广告竞争度和搜索意图，再给最多 30 个相关词和 30 个问句，每个都带搜索量和难度，可选国家。 成功取到数据一次 $0.0124。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/semrush/keywords/get/"
---
[数据接口](../../../apis.md) / [Semrush](../../semrush.md)


# Semrush 关键词数据 API

一个关键词在 Semrush 上的月搜索量、难度、每次点击的广告价、广告竞争度和搜索意图，再给最多 30 个相关词和 30 个问句，每个都带搜索量和难度，可选国家。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/semrush/keywords/get` |
| ID | `semrush.keywords.get` |
| 价格 | **$0.0124** / 次 |
| 返回 | 一个 关键词对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 一次查一个词，一般 6–20 秒，超时时间建议设 60 秒。要查一批词，用 `seo.keywords.metrics.list`。没有这个词时返回 404，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词 |
| `country` | string | 否 | 哪个国家或地区的 Google 数据，两位大写国家代码，支持 100 个，不含中国大陆，默认 `US` |

## 返回字段

`data.item` 是一个「关键词」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `keyword` | string | 关键词 |
| `platform` | string | 数据来自哪里：ahrefs、semrush、google_search、seo |
| `country` | string \| null | 哪个国家的数据，两位国家代码 |
| `volume` | number \| null | 一个月大约搜多少次；没有数字时为 null |
| `difficulty` | number \| null | 难度，0–100，越大越难排到前 10 |
| `cpc_usd` | number \| null | 搜索广告每次点击大约多少美元 |
| `competition` | number \| null | 广告主抢这个词的激烈程度，0–1 |
| `intents` | string[] | 搜索意图：informational 找资料、navigational 找某个网站、commercial 比较选购、transactional 要下单 |
| `referring_domains_median` | number \| null | 现在排在前面的网页，有多少个网站链接过来（中位数） |
| `related_keywords / questions` | {keyword, volume, difficulty}[] | 相关词和问句，各最多 30 个，搜得最多的在前 |

## 什么时候扣费

成功取到数据一次 $0.0124。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=semrush.keywords.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/semrush/keywords/get?keyword=running+shoes" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/semrush/keywords/get",
    params={"keyword": "running shoes"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/semrush/keywords/get?keyword=running+shoes", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "semrush.keywords.get",
  "params": {
    "keyword": "running shoes"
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
      "platform": "semrush",
      "keyword": "running shoes",
      "country": "US",
      "volume": 246000,
      "difficulty": 45,
      "cpc_usd": 0.5,
      "competition": 1,
      "intents": [
        "commercial"
      ],
      "referring_domains_median": 8,
      "related_keywords": [
        {
          "keyword": "trail running shoes",
          "volume": 135000,
          "difficulty": 43
        }
      ],
      "questions": [
        {
          "keyword": "what are the best running shoes",
          "volume": 3600,
          "difficulty": 26
        }
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "semrush.keywords.get",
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

- [Semrush 网站概况](https://feedmcp.com/zh/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0124

## 常见问题

### Semrush 关键词数据接口多少钱？

成功取到数据一次 $0.0124。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

查网站传主域名，例如 nike.com；查关键词传关键词，用 country 选国家。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `semrush.keywords.get`。

---

网页版: https://feedmcp.com/zh/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/semrush/keywords/get/](https://feedmcp.com/zh/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
