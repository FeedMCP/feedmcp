---
title: "网站流量最多的网页 API：每次 $0.0698 | FeedMCP"
description: "一个网站里哪些网页从 Google 拿到流量：排名词最多的 100 个网页，每个带每月大约的流量、值多少广告费、有多少个词排在前 3 和前 10，以及排名新增、上升、下降的词数，可选国家。 查成一次 $0.0698，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/seo/domains/pages/list/"
---
[数据接口](../../../../apis.md) / [SEO 关键词和外链](../../../seo.md)


# 网站流量最多的网页 API

一个网站里哪些网页从 Google 拿到流量：排名词最多的 100 个网页，每个带每月大约的流量、值多少广告费、有多少个词排在前 3 和前 10，以及排名新增、上升、下降的词数，可选国家。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/seo/domains/pages/list` |
| ID | `seo.domains.pages.list` |
| 价格 | **$0.0698** / 次 |
| 返回 | 一页 网站里的网页对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 按排名词的多少排，不是按流量排，想看流量最大的自己按 `metrics.monthly_traffic` 排一下。子域名的网页也算在内。没有下一页。没有数据也算一次调用，照常收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `domain` | string | 是 | 网站主域名，例如 nike.com，传这个网站的链接也行；不要传子域名 |
| `country` | string | 否 | 哪个国家或地区的 Google 数据，两位大写国家代码，支持 94 个，不含中国大陆，默认 `US` |
| `language` | string | 否 | 哪种语言的搜索，两位小写语言代码，例如 en、de；不传就用当地的主要语言 |

## 返回字段

`data.items` 是一组「网站里的网页」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id / url` | string | 网页的网址 |
| `platform` | string | 固定是 seo |
| `metrics.monthly_traffic` | number \| null | 每月大约从 Google 自然搜索来多少访问 |
| `metrics.traffic_value_usd` | number \| null | 这些流量用广告来买每月大约多少美元 |
| `metrics.keywords` | number \| null | 有排名的关键词数 |
| `metrics.keywords_top_3 / keywords_top_10` | number \| null | 排在前 3、前 10 的关键词数 |
| `metrics.keywords_new / keywords_up / keywords_down` | number \| null | 新有排名、排名上升、排名下降的关键词数 |

## 什么时候扣费

查成一次 $0.0698，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=seo.domains.pages.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/seo/domains/pages/list?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/seo/domains/pages/list",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/seo/domains/pages/list?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "seo.domains.pages.list",
  "params": {
    "domain": "nike.com"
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
        "id": "https://example.com/backpacks",
        "url": "https://example.com/backpacks",
        "metrics": {
          "monthly_traffic": 8000,
          "traffic_value_usd": 4000,
          "keywords": 900,
          "keywords_top_3": 12,
          "keywords_top_10": 80,
          "keywords_new": 30,
          "keywords_up": 120,
          "keywords_down": 90
        }
      },
      {
        "platform": "seo",
        "id": "https://example.com/tents",
        "url": "https://example.com/tents",
        "metrics": {
          "monthly_traffic": 5000,
          "traffic_value_usd": 3000,
          "keywords": 900,
          "keywords_top_3": 12,
          "keywords_top_10": 80,
          "keywords_new": 30,
          "keywords_up": 120,
          "keywords_down": 90
        }
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "seo.domains.pages.list",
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
- [网站的搜索竞争对手](https://feedmcp.com/zh/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0465
- [和竞品的关键词差距](https://feedmcp.com/zh/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0543
- [外链明细](https://feedmcp.com/zh/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0775
- [链接过来的网站](https://feedmcp.com/zh/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.062
- [外链锚文本](https://feedmcp.com/zh/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.062
- [关键词搜索量和难度（批量）](https://feedmcp.com/zh/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0698
- [长尾关键词](https://feedmcp.com/zh/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0698
- [AI 提问量](https://feedmcp.com/zh/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0558

## 常见问题

### 网站流量最多的网页接口多少钱？

查成一次 $0.0698，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

查网站传主域名，例如 nike.com，不要传子域名；查关键词传关键词，用 country 选国家。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `seo.domains.pages.list`。

---

网页版: https://feedmcp.com/zh/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/seo/domains/pages/list/](https://feedmcp.com/zh/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
