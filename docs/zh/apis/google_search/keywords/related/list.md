---
title: "Google 相关问题和相关搜索 API：每次 $0.003 | FeedMCP"
description: "搜一个词时，Google 结果页上的「大家还问」问题和底部的相关搜索，可选国家、语言和设备，用来写常见问题、找选题和长尾词。 成功取到一次 $0.003。没有相关的词、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/google_search/keywords/related/list/"
---
[数据接口](../../../../apis.md) / [Google 搜索](../../../google_search.md)


# Google 相关问题和相关搜索 API

搜一个词时，Google 结果页上的「大家还问」问题和底部的相关搜索，可选国家、语言和设备，用来写常见问题、找选题和长尾词。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/google_search/keywords/related/list` |
| ID | `google_search.keywords.related.list` |
| 价格 | **$0.003** / 次 |
| 返回 | 一页 热榜条目对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `label` 是 question 的是「大家还问」的问题，是 related 的是页面底部的相关搜索，两组各自排名。一般问题 4 个、相关搜索 4–8 个。冷门的词可能没有，返回空列表，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词 |
| `country` | `US` / `GB` / `CA` / `AU` / `NZ` / `IE` / `IN` / `SG` / `JP` / `KR` / `TW` / `HK` / `MY` / `TH` / `ID` / `PH` / `VN` / `DE` / `FR` / `ES` / `IT` / `NL` / `SE` / `PL` / `CH` / `AT` / `BE` / `PT` / `DK` / `NO` / `FI` / `TR` / `AE` / `SA` / `IL` / `ZA` / `BR` / `MX` / `AR` / `CL` / `CO` / `CZ` / `GR` / `HU` / `RO` / `UA` / `EG` / `NG` / `KE` / `PK` / `BD` / `RU` | 否 | 从哪个国家或地区搜，两位国家代码，默认 `US` |
| `language` | `en` / `zh-CN` / `zh-TW` / `ja` / `ko` / `es` / `fr` / `de` / `it` / `pt` / `pt-BR` / `nl` / `pl` / `ru` / `tr` / `ar` / `id` / `th` / `vi` / `hi` | 否 | 搜索语言，和关键词一致，搜中文时传 zh-CN 或 zh-TW，默认 `en` |
| `device` | `desktop` / `mobile` | 否 | 看电脑（desktop）还是手机（mobile）上的结果，默认 `desktop` |

## 返回字段

`data.items` 是一组「热榜条目」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `rank` | number | 排名；0 表示置顶 |
| `platform` | string | 平台 |
| `keyword` | string | 热搜词 |
| `heat` | number \| null | 热度值（各平台口径不同） |
| `label` | string \| null | 标签，例如「置顶」「热」 |
| `url` | string \| null | 在平台上搜索这个词的链接 |

## 什么时候扣费

成功取到一次 $0.003。没有相关的词、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=google_search.keywords.related.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_search/keywords/related/list?keyword=best+running+shoes" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_search/keywords/related/list",
    params={"keyword": "best running shoes"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_search/keywords/related/list?keyword=best+running+shoes", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "google_search.keywords.related.list",
  "params": {
    "keyword": "best running shoes"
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
    "items": [
      {
        "rank": 1,
        "platform": "google_search",
        "keyword": "Which running shoes are best for beginners?",
        "heat": null,
        "label": "question",
        "url": "https://www.google.com/search?q=Which%20running%20shoes%20are%20best%20for%20beginners%3F"
      },
      {
        "rank": 2,
        "platform": "google_search",
        "keyword": "How long do running shoes last?",
        "heat": null,
        "label": "question",
        "url": "https://www.google.com/search?q=How%20long%20do%20running%20shoes%20last%3F"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "google_search.keywords.related.list",
    "platform": "google_search",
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

## Google 搜索的其他接口

- [Google 搜索结果](https://feedmcp.com/zh/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Google 关键词搜索量（批量）](https://feedmcp.com/zh/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.2511

## 常见问题

### Google 相关问题和相关搜索接口多少钱？

成功取到一次 $0.003。没有相关的词、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

不用 ID：传关键词，用 country 选国家、language 选语言。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `google_search.keywords.related.list`。

---

网页版: https://feedmcp.com/zh/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/google_search/keywords/related/list/](https://feedmcp.com/zh/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
