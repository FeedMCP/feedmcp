---
title: "关键词搜索量和难度（批量） API：每次 $0.0698 | FeedMCP"
description: "一次查最多 100 个关键词：月搜索量、难度（0–100）、每次点击的广告价、广告竞争度、出价区间、搜索意图和最近 12 个月每月的搜索量，可选国家。查一个词和查 100 个词一个价。 查成一次 $0.0698，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/seo/keywords/metrics/list/"
---
[数据接口](../../../../apis.md) / [SEO 关键词和外链](../../../seo.md)


# 关键词搜索量和难度（批量） API

一次查最多 100 个关键词：月搜索量、难度（0–100）、每次点击的广告价、广告竞争度、出价区间、搜索意图和最近 12 个月每月的搜索量，可选国家。查一个词和查 100 个词一个价。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/seo/keywords/metrics/list` |
| ID | `seo.keywords.metrics.list` |
| 价格 | **$0.0698** / 次 |
| 返回 | 一页 关键词对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 把要查的词攒在一起传，查一个和查 100 个一个价；只查一个词，`semrush.keywords.get` 更便宜。每个词最多 80 个字符、10 个单词。查不到的词不在结果里，写在 `warnings`。没有数据也算一次调用，照常收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keywords` | string | 是 | 关键词，最多 100 个，用逗号隔开 |
| `country` | string | 否 | 哪个国家或地区的 Google 数据，两位大写国家代码，支持 94 个，不含中国大陆，默认 `US` |
| `language` | string | 否 | 哪种语言的搜索，两位小写语言代码，例如 en、de；不传就用当地的主要语言 |

## 返回字段

`data.items` 是一组「关键词」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `keyword` | string | 关键词 |
| `platform` | string | 数据来自哪里：ahrefs、semrush、google_search、seo |
| `country` | string \| null | 哪个国家的数据，两位国家代码 |
| `volume` | number \| null | 一个月大约搜多少次；没有数字时为 null |
| `difficulty` | number \| null | 难度，0–100，越大越难排到前 10 |
| `cpc_usd` | number \| null | 搜索广告每次点击大约多少美元 |
| `competition_level` | string \| null | 广告主抢这个词的激烈程度：low、medium、high |
| `bid_low_usd / bid_high_usd` | number \| null | 广告排到结果上方，出价大约从多少到多少美元 |
| `intents` | string[] | 搜索意图：informational 找资料、navigational 找某个网站、commercial 比较选购、transactional 要下单 |
| `monthly` | {month, volume}[] | 最近 12 个月每月的搜索量，从早到晚，month 是 YYYY-MM |
| `updated_at` | string \| null | 数字是什么时候更新的，ISO 8601 |

## 什么时候扣费

查成一次 $0.0698，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=seo.keywords.metrics.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/seo/keywords/metrics/list?keywords=running+shoes%2C+trail+shoes" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/seo/keywords/metrics/list",
    params={"keywords": "running shoes, trail shoes"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/seo/keywords/metrics/list?keywords=running+shoes%2C+trail+shoes", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "seo.keywords.metrics.list",
  "params": {
    "keywords": "running shoes, trail shoes"
  },
  "max_price": "0.0698"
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
        "platform": "seo",
        "keyword": "running shoes",
        "country": "US",
        "volume": 246000,
        "difficulty": 35,
        "cpc_usd": 1.48,
        "competition_level": "low",
        "bid_low_usd": 0.26,
        "bid_high_usd": 2.33,
        "intents": [
          "commercial"
        ],
        "monthly": [
          {
            "month": "2025-10",
            "volume": 10500
          },
          {
            "month": "2025-11",
            "volume": 11000
          }
        ],
        "updated_at": "2025-11-18T00:00:00.000Z"
      },
      {
        "platform": "seo",
        "keyword": "trail shoes",
        "country": "US",
        "volume": 196000,
        "difficulty": 35,
        "cpc_usd": 1.48,
        "competition_level": "low",
        "bid_low_usd": 0.26,
        "bid_high_usd": 2.33,
        "intents": [
          "commercial"
        ],
        "monthly": [
          {
            "month": "2025-10",
            "volume": 10500
          },
          {
            "month": "2025-11",
            "volume": 11000
          }
        ],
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
    "endpoint": "seo.keywords.metrics.list",
    "platform": "seo",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0698",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## SEO 关键词和外链的其他接口

- [网站排名的关键词](https://feedmcp.com/zh/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.1008
- [网站流量最多的网页](https://feedmcp.com/zh/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0698
- [网站的搜索竞争对手](https://feedmcp.com/zh/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0465
- [和竞品的关键词差距](https://feedmcp.com/zh/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0543
- [外链明细](https://feedmcp.com/zh/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0775
- [链接过来的网站](https://feedmcp.com/zh/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.062
- [外链锚文本](https://feedmcp.com/zh/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.062
- [长尾关键词](https://feedmcp.com/zh/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0698
- [AI 提问量](https://feedmcp.com/zh/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0558

## 常见问题

### 关键词搜索量和难度（批量）接口多少钱？

查成一次 $0.0698，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

查网站传主域名，例如 nike.com，不要传子域名；查关键词传关键词，用 country 选国家。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `seo.keywords.metrics.list`。

---

网页版: https://feedmcp.com/zh/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/seo/keywords/metrics/list/](https://feedmcp.com/zh/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
