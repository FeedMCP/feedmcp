---
title: "Google 搜索联想词 API：每次 $0.003 | FeedMCP"
description: "在 Google 搜索框里输入一个词时，下拉框里联想出来的词，最多 10 个，可选网页、图片、新闻、YouTube 和购物，以及国家和语言，用来找长尾关键词。 成功取到一次 $0.003。没有相关的词、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/google_trends/suggestions/list/"
---
[数据接口](../../../apis.md) / [Google 趋势](../../google_trends.md)


# Google 搜索联想词 API

在 Google 搜索框里输入一个词时，下拉框里联想出来的词，最多 10 个，可选网页、图片、新闻、YouTube 和购物，以及国家和语言，用来找长尾关键词。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/google_trends/suggestions/list` |
| ID | `google_trends.suggestions.list` |
| 价格 | **$0.003** / 次 |
| 返回 | 一页 热榜条目对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 按 Google 给的顺序排。Google 不公开搜索量，`heat` 为 null。冷门的词没有联想词，返回空列表，不收费。想挖更多词，可以在关键词后面加一个字母或一个词，再查一次。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词 |
| `country` | `US` / `GB` / `CA` / `AU` / `NZ` / `IE` / `IN` / `SG` / `JP` / `KR` / `TW` / `HK` / `MY` / `TH` / `ID` / `PH` / `VN` / `DE` / `FR` / `ES` / `IT` / `NL` / `SE` / `PL` / `CH` / `AT` / `BE` / `PT` / `DK` / `NO` / `FI` / `TR` / `AE` / `SA` / `IL` / `ZA` / `BR` / `MX` / `AR` / `CL` / `CO` / `CZ` / `GR` / `HU` / `RO` / `UA` / `EG` / `NG` / `KE` / `PK` / `BD` / `RU` | 否 | 从哪个国家或地区搜，两位国家代码，默认 `US` |
| `language` | `en` / `zh-CN` / `zh-TW` / `ja` / `ko` / `es` / `fr` / `de` / `it` / `pt` / `pt-BR` / `nl` / `pl` / `ru` / `tr` / `ar` / `id` / `th` / `vi` / `hi` | 否 | 语言，和关键词一致，搜中文时传 zh-CN 或 zh-TW，默认 `en` |
| `type` | `web` / `images` / `news` / `youtube` / `shopping` | 否 | 哪种搜索：web 网页、images 图片、news 新闻、youtube YouTube、shopping 购物，默认 `web` |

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

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=google_trends.suggestions.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_trends/suggestions/list?keyword=best+wireless+earbuds+for" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_trends/suggestions/list",
    params={"keyword": "best wireless earbuds for"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_trends/suggestions/list?keyword=best+wireless+earbuds+for", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "google_trends.suggestions.list",
  "params": {
    "keyword": "best wireless earbuds for"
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
        "platform": "google_trends",
        "keyword": "best wireless earbuds for running",
        "heat": null,
        "label": null,
        "url": "https://www.google.com/search?q=best%20wireless%20earbuds%20for%20running"
      },
      {
        "rank": 2,
        "platform": "google_trends",
        "keyword": "best wireless earbuds for small ears",
        "heat": null,
        "label": null,
        "url": "https://www.google.com/search?q=best%20wireless%20earbuds%20for%20small%20ears"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "google_trends.suggestions.list",
    "platform": "google_trends",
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

## Google 趋势的其他接口

- [Google 趋势走势](https://feedmcp.com/zh/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0062
- [Google 趋势对比](https://feedmcp.com/zh/apis/google_trends/keywords/compare/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0062
- [Google 热搜榜](https://feedmcp.com/zh/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Google 趋势分地区热度](https://feedmcp.com/zh/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Google 趋势相关词](https://feedmcp.com/zh/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003

## 常见问题

### Google 搜索联想词接口多少钱？

成功取到一次 $0.003。没有相关的词、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

不用 ID：传关键词，用 country 选国家。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `google_trends.suggestions.list`。

---

网页版: https://feedmcp.com/zh/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/google_trends/suggestions/list/](https://feedmcp.com/zh/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
