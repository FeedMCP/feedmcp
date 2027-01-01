---
title: "Ahrefs 关键词建议 API：每次 $0.0086 | FeedMCP"
description: "从一个词出发，拿到 Ahrefs 给的最多 20 个相关词和 20 个问句，每个带搜索量区间和难度档。 查成一次 $0.0086，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/ahrefs/keywords/related/list/"
---
[数据接口](../../../../apis.md) / [Ahrefs](../../../ahrefs.md)


# Ahrefs 关键词建议 API

从一个词出发，拿到 Ahrefs 给的最多 20 个相关词和 20 个问句，每个带搜索量区间和难度档。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/ahrefs/keywords/related/list` |
| ID | `ahrefs.keywords.related.list` |
| 价格 | **$0.0086** / 次 |
| 返回 | 一页 关键词对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 搜索量只给区间，难度只给档位，很多词没有难度。要精确数字，把挑出来的词传给 `seo.keywords.metrics.list`，一次最多 100 个。没有下一页。没有数据也算一次调用，照常收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词 |
| `country` | string | 否 | 哪个国家或地区的 Google 数据，两位大写国家代码，支持 94 个，不含中国大陆，默认 `US` |

## 返回字段

`data.items` 是一组「关键词」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `keyword` | string | 关键词 |
| `platform` | string | 数据来自哪里：ahrefs、semrush、google_search、seo |
| `country` | string \| null | 哪个国家的数据，两位国家代码 |
| `type` | string | idea 相关词、question 问句 |
| `volume` | number \| null | 一个月大约搜多少次；没有数字时为 null |
| `volume_range` | string \| null | 月搜索量的区间，例如 1000+、10000+、<100 |
| `difficulty_level` | string \| null | 难度档：easy、medium、hard、super_hard；没有数据时为 null |
| `updated_at` | string \| null | 数字是什么时候更新的，ISO 8601 |

## 什么时候扣费

查成一次 $0.0086，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=ahrefs.keywords.related.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/ahrefs/keywords/related/list?keyword=running+shoes" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/ahrefs/keywords/related/list",
    params={"keyword": "running shoes"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/ahrefs/keywords/related/list?keyword=running+shoes", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "ahrefs.keywords.related.list",
  "params": {
    "keyword": "running shoes"
  },
  "max_price": "0.0086"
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
        "platform": "ahrefs",
        "keyword": "running shoes for women",
        "country": "US",
        "type": "idea",
        "volume": null,
        "volume_range": "10000+",
        "difficulty_level": "medium",
        "updated_at": "2025-11-18T00:00:00.000Z"
      },
      {
        "platform": "ahrefs",
        "keyword": "how to choose running shoes",
        "country": "US",
        "type": "question",
        "volume": null,
        "volume_range": "1000+",
        "difficulty_level": "easy",
        "updated_at": "2025-11-18T00:00:00.000Z"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "ahrefs.keywords.related.list",
    "platform": "ahrefs",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0086",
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
- [Ahrefs 关键词难度](https://feedmcp.com/zh/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0124

## 常见问题

### Ahrefs 关键词建议接口多少钱？

查成一次 $0.0086，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

查网站传域名，例如 nike.com；查关键词传关键词，用 country 选国家。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `ahrefs.keywords.related.list`。

---

网页版: https://feedmcp.com/zh/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/ahrefs/keywords/related/list/](https://feedmcp.com/zh/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
