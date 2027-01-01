---
title: "Google 搜索结果 API：每次 $0.003 | FeedMCP"
description: "一个关键词在 Google 上的自然搜索结果：排第几、标题、网址、摘要、网站名和日期，可选国家、语言、手机或电脑、最近多久，一次取 10 到 30 个，可往后翻到第 100 名，用来查排名、盯竞品。 成功调用一次 $0.003，空结果也算一次（搜索的空结果也是答案）。参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/google_search/results/search/"
---
[数据接口](../../../apis.md) / [Google 搜索](../../google_search.md)


# Google 搜索结果 API

一个关键词在 Google 上的自然搜索结果：排第几、标题、网址、摘要、网站名和日期，可选国家、语言、手机或电脑、最近多久，一次取 10 到 30 个，可往后翻到第 100 名，用来查排名、盯竞品。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/google_search/results/search` |
| ID | `google_search.results.search` |
| 价格 | **$0.003** / 次 |
| 返回 | 一页 搜索结果对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 只给自然结果，不含广告、地图和 AI 概览。Google 一页有时不满 10 个，名次以 `position` 为准。要看前 30 名，把 `pages` 设为 3，一次就能拿到，价钱一样；再往后翻每页约 10 个。一般 3–10 秒，超时时间建议设 60 秒。查某个网站排第几：在结果里找它的域名，前 30 名没有就往后翻。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词 |
| `country` | `US` / `GB` / `CA` / `AU` / `NZ` / `IE` / `IN` / `SG` / `JP` / `KR` / `TW` / `HK` / `MY` / `TH` / `ID` / `PH` / `VN` / `DE` / `FR` / `ES` / `IT` / `NL` / `SE` / `PL` / `CH` / `AT` / `BE` / `PT` / `DK` / `NO` / `FI` / `TR` / `AE` / `SA` / `IL` / `ZA` / `BR` / `MX` / `AR` / `CL` / `CO` / `CZ` / `GR` / `HU` / `RO` / `UA` / `EG` / `NG` / `KE` / `PK` / `BD` / `RU` | 否 | 从哪个国家或地区搜，两位国家代码，默认 `US` |
| `language` | `en` / `zh-CN` / `zh-TW` / `ja` / `ko` / `es` / `fr` / `de` / `it` / `pt` / `pt-BR` / `nl` / `pl` / `ru` / `tr` / `ar` / `id` / `th` / `vi` / `hi` | 否 | 搜索语言，和关键词一致，搜中文时传 zh-CN 或 zh-TW，默认 `en` |
| `device` | `desktop` / `mobile` | 否 | 看电脑（desktop）还是手机（mobile）上的结果，默认 `desktop` |
| `pages` | integer | 否 | 第一次取几页，一页约 10 个，最多 3 页，价钱一样，默认 `1` |
| `time` | `any` / `day` / `week` / `month` / `year` | 否 | 只看最近多久发布的：any 不限、day 一天、week 一周、month 一个月、year 一年，默认 `any` |
| `cursor` | string | 否 | 翻页游标。第一页不传；下一页传上一页返回的 page.next_cursor。每一页单独计费 |

## 返回字段

`data.items` 是一组「搜索结果」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `position` | number | 自然结果里排第几，翻页后接着数 |
| `url` | string | 网页链接 |
| `title` | string \| null | 标题 |
| `snippet` | string \| null | 摘要 |
| `site` | string \| null | 网站名 |
| `date` | string \| null | Google 显示的日期原文，例如 Dec 8, 2026、4 weeks ago |
| `platform` | string | 固定是 google_search |

## 什么时候扣费

成功调用一次 $0.003，空结果也算一次（搜索的空结果也是答案）。参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=google_search.results.search&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_search/results/search?keyword=best+running+shoes" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_search/results/search",
    params={"keyword": "best running shoes"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_search/results/search?keyword=best+running+shoes", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "google_search.results.search",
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
        "platform": "google_search",
        "position": 1,
        "url": "https://www.example.com/best-running-shoes",
        "title": "Best running shoes, tested (example.com)",
        "snippet": "We compared 30 pairs on roads and trails.",
        "site": "example.com",
        "date": "Nov 18, 2025"
      },
      {
        "platform": "google_search",
        "position": 2,
        "url": "https://www.example.org/best-running-shoes",
        "title": "Best running shoes, tested (example.org)",
        "snippet": "We compared 30 pairs on roads and trails.",
        "site": "example.org",
        "date": null
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "google_search.results.search",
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

- [Google 相关问题和相关搜索](https://feedmcp.com/zh/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Google 关键词搜索量（批量）](https://feedmcp.com/zh/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.2511

## 常见问题

### Google 搜索结果接口多少钱？

成功调用一次 $0.003，空结果也算一次（搜索的空结果也是答案）。参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

不用 ID：传关键词，用 country 选国家、language 选语言。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `google_search.results.search`。

---

网页版: https://feedmcp.com/zh/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/google_search/results/search/](https://feedmcp.com/zh/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
