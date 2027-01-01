---
title: "Google 趋势走势 API：每次 $0.0062 | FeedMCP"
description: "一个词的搜索热度怎么变：0–100 的走势，最近一小时到 2004 年至今都能看，可选国家，用来看淡旺季、判断一个词是在涨还是在跌。 查成一次 $0.0062，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/google_trends/keywords/history/get/"
---
[数据接口](../../../../apis.md) / [Google 趋势](../../../google_trends.md)


# Google 趋势走势 API

一个词的搜索热度怎么变：0–100 的走势，最近一小时到 2004 年至今都能看，可选国家，用来看淡旺季、判断一个词是在涨还是在跌。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/google_trends/keywords/history/get` |
| ID | `google_trends.keywords.history.get` |
| 价格 | **$0.0062** / 次 |
| 返回 | 一个 热度走势对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `value` 是相对热度，不是搜索次数。一年和五年是每周一个点，一个月和三个月每天一个点，all 每月一个点。最后一个点常常还没算完，会偏低。冷门的词会有很多 0；查台湾、香港时用繁体字。一般 2–5 秒。没有数据也算一次调用，照常收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词 |
| `country` | string | 否 | 哪个国家或地区，两位大写国家代码，不含中国大陆，默认 `US` |
| `time` | `hour` / `four_hours` / `day` / `week` / `month` / `quarter` / `year` / `five_years` / `all` | 否 | 最近多久：hour 一小时、four_hours 四小时、day 一天、week 一周、month 一个月、quarter 三个月、year 一年、five_years 五年、all 从 2004 年到现在，默认 `year` |

## 返回字段

`data.item` 是一个「热度走势」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `keyword` | string | 关键词 |
| `platform` | string | 固定是 google_trends |
| `country` | string | 哪个国家或地区 |
| `time` | string | 最近多久，和传的 time 一样 |
| `points` | {date, value}[] | 走势，从早到晚。value 0–100，这段时间里最高的是 100；对比几个词时，所有词里最高的是 100 |

## 什么时候扣费

查成一次 $0.0062，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=google_trends.keywords.history.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/google_trends/keywords/history/get?keyword=running+shoes" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google_trends/keywords/history/get",
    params={"keyword": "running shoes"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google_trends/keywords/history/get?keyword=running+shoes", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "google_trends.keywords.history.get",
  "params": {
    "keyword": "running shoes"
  },
  "max_price": "0.0062"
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
      "platform": "google_trends",
      "keyword": "running shoes",
      "country": "US",
      "time": "year",
      "points": [
        {
          "date": "2025-11-02",
          "value": 40
        },
        {
          "date": "2025-11-09",
          "value": 55
        },
        {
          "date": "2025-11-16",
          "value": 100
        }
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "google_trends.keywords.history.get",
    "platform": "google_trends",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0062",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## Google 趋势的其他接口

- [Google 趋势对比](https://feedmcp.com/zh/apis/google_trends/keywords/compare/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0062
- [Google 搜索联想词](https://feedmcp.com/zh/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Google 热搜榜](https://feedmcp.com/zh/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Google 趋势分地区热度](https://feedmcp.com/zh/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Google 趋势相关词](https://feedmcp.com/zh/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003

## 常见问题

### Google 趋势走势接口多少钱？

查成一次 $0.0062，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

不用 ID：传关键词，用 country 选国家。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `google_trends.keywords.history.get`。

---

网页版: https://feedmcp.com/zh/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/google_trends/keywords/history/get/](https://feedmcp.com/zh/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
