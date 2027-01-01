---
title: "Google 关键词搜索量（批量） API：每次 $0.2511 | FeedMCP"
description: "一次查最多 1,000 个关键词在美国 Google 上的月搜索量，以及最近 12 个月每月的搜索量。一次一个价，词越多越划算；100 个以内用 seo.keywords.metrics.list 更便宜，还有难度和出价。 查成一次 $0.2511，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/google_search/keywords/volume/list/"
---
[数据接口](../../../../apis.md) / [Google 搜索](../../../google_search.md)


# Google 关键词搜索量（批量） API

一次查最多 1,000 个关键词在美国 Google 上的月搜索量，以及最近 12 个月每月的搜索量。一次一个价，词越多越划算；100 个以内用 seo.keywords.metrics.list 更便宜，还有难度和出价。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/google_search/keywords/volume/list` |
| ID | `google_search.keywords.volume.list` |
| 价格 | **$0.2511** / 次 |
| 返回 | 一页 关键词对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 只有美国的数据。一次一个价，和传几个词无关；100 个以内、要看别的国家，或者要难度和出价，用 `seo.keywords.metrics.list`。查不到的词不在结果里，写在 `warnings`。用 HTTP 调用时参数在网址里，词很多就分几次传。没有数据也算一次调用，照常收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keywords` | string | 是 | 关键词，最多 1,000 个，用逗号隔开 |

## 返回字段

`data.items` 是一组「关键词」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `keyword` | string | 关键词 |
| `platform` | string | 数据来自哪里：ahrefs、semrush、google_search、seo |
| `country` | string \| null | 哪个国家的数据，两位国家代码 |
| `volume` | number \| null | 一个月大约搜多少次；没有数字时为 null |
| `monthly` | {month, volume}[] | 最近 12 个月每月的搜索量，从早到晚，month 是 YYYY-MM |

## 什么时候扣费

查成一次 $0.2511，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=google_search.keywords.volume.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_search/keywords/volume/list?keywords=running+shoes%2C+trail+shoes" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_search/keywords/volume/list",
    params={"keywords": "running shoes, trail shoes"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_search/keywords/volume/list?keywords=running+shoes%2C+trail+shoes", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "google_search.keywords.volume.list",
  "params": {
    "keywords": "running shoes, trail shoes"
  },
  "max_price": "0.2511"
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
        "platform": "google_search",
        "keyword": "running shoes",
        "country": "US",
        "volume": 11000,
        "monthly": [
          {
            "month": "2025-10",
            "volume": 10500
          },
          {
            "month": "2025-11",
            "volume": 11000
          }
        ]
      },
      {
        "platform": "google_search",
        "keyword": "trail shoes",
        "country": "US",
        "volume": 10000,
        "monthly": [
          {
            "month": "2025-10",
            "volume": 10500
          },
          {
            "month": "2025-11",
            "volume": 11000
          }
        ]
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "google_search.keywords.volume.list",
    "platform": "google_search",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.2511",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## Google 搜索的其他接口

- [Google 搜索结果](https://feedmcp.com/zh/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Google 相关问题和相关搜索](https://feedmcp.com/zh/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003

## 常见问题

### Google 关键词搜索量（批量）接口多少钱？

查成一次 $0.2511，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

不用 ID：传关键词，用 country 选国家、language 选语言。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `google_search.keywords.volume.list`。

---

网页版: https://feedmcp.com/zh/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/google_search/keywords/volume/list/](https://feedmcp.com/zh/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
