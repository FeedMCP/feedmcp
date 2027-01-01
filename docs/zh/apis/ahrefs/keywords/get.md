---
title: "Ahrefs 关键词难度 API：每次 $0.0124 | FeedMCP"
description: "一个关键词在 Ahrefs 上的难度 KD（0–100）、月搜索量、每次点击的广告价，以及排到前 10 大约要多少个网站链接过来。 查成一次 $0.0124，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/ahrefs/keywords/get/"
---
[数据接口](../../../apis.md) / [Ahrefs](../../ahrefs.md)


# Ahrefs 关键词难度 API

一个关键词在 Ahrefs 上的难度 KD（0–100）、月搜索量、每次点击的广告价，以及排到前 10 大约要多少个网站链接过来。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/ahrefs/keywords/get` |
| ID | `ahrefs.keywords.get` |
| 价格 | **$0.0124** / 次 |
| 返回 | 一个 关键词对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 一般 10–30 秒，超时时间建议设 60 秒。有的词 Ahrefs 只给难度，搜索量是 null。只要搜索量的话，`semrush.keywords.get` 更快。没有数据也算一次调用，照常收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词 |
| `country` | string | 否 | 哪个国家或地区的 Google 数据，两位大写国家代码，支持 94 个，不含中国大陆，默认 `US` |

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
| `referring_domains_needed` | number \| null | 排到前 10 大约要多少个网站链接过来 |
| `updated_at` | string \| null | 数字是什么时候更新的，ISO 8601 |

## 什么时候扣费

查成一次 $0.0124，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=ahrefs.keywords.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/ahrefs/keywords/get?keyword=kaffeemaschine" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/ahrefs/keywords/get",
    params={"keyword": "kaffeemaschine"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/ahrefs/keywords/get?keyword=kaffeemaschine", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "ahrefs.keywords.get",
  "params": {
    "keyword": "kaffeemaschine"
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
      "platform": "ahrefs",
      "keyword": "kaffeemaschine",
      "country": "US",
      "volume": 54000,
      "difficulty": 28,
      "cpc_usd": 0.45,
      "referring_domains_needed": 33,
      "updated_at": "2025-11-18T00:00:00.000Z"
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "ahrefs.keywords.get",
    "platform": "ahrefs",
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

## Ahrefs的其他接口

- [Ahrefs 网站概况](https://feedmcp.com/zh/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0116
- [Ahrefs 外链](https://feedmcp.com/zh/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0233
- [Ahrefs 关键词建议](https://feedmcp.com/zh/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0086

## 常见问题

### Ahrefs 关键词难度接口多少钱？

查成一次 $0.0124，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

查网站传域名，例如 nike.com；查关键词传关键词，用 country 选国家。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `ahrefs.keywords.get`。

---

网页版: https://feedmcp.com/zh/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/ahrefs/keywords/get/](https://feedmcp.com/zh/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
