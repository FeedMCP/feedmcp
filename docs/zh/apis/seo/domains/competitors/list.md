---
title: "网站的搜索竞争对手 API：每次 $0.0465 | FeedMCP"
description: "和一个网站在 Google 上抢同一批关键词的网站，最多 50 个：共同的关键词数、平均排名、一共有多少个排名词、每月大约的流量和值多少广告费，可选国家。 成功取到数据一次 $0.0465。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/seo/domains/competitors/list/"
---
[数据接口](../../../../apis.md) / [SEO 关键词和外链](../../../seo.md)


# 网站的搜索竞争对手 API

和一个网站在 Google 上抢同一批关键词的网站，最多 50 个：共同的关键词数、平均排名、一共有多少个排名词、每月大约的流量和值多少广告费，可选国家。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/seo/domains/competitors/list` |
| ID | `seo.domains.competitors.list` |
| 价格 | **$0.0465** / 次 |
| 返回 | 一页 网站对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 按共同关键词数排，YouTube、Reddit 这种什么词都有排名的大站会排在前面，看的时候可以先去掉。没有数据时返回空列表，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `domain` | string | 是 | 网站主域名，例如 nike.com，传这个网站的链接也行；不要传子域名 |
| `country` | string | 否 | 哪个国家或地区的 Google 数据，两位大写国家代码，支持 94 个，不含中国大陆，默认 `US` |
| `language` | string | 否 | 哪种语言的搜索，两位小写语言代码，例如 en、de；不传就用当地的主要语言 |

## 返回字段

`data.items` 是一组「网站」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `rank` | number | 名次：同类网站里 1 是最像的，竞争对手和来源网站按返回顺序 |
| `id` | string | 域名，可以直接传给其他查网站的接口 |
| `platform` | string | 数据来自哪里：similarweb、ahrefs、semrush、seo |
| `url` | string | 网站链接 |
| `metrics.monthly_traffic` | number \| null | 每月自然搜索流量（估算） |
| `metrics.keywords` | number \| null | 在 Google 上有排名的关键词数 |
| `metrics.shared_keywords` | number \| null | 两个网站都有排名的关键词数 |
| `metrics.average_position` | number \| null | 这个网站在共同关键词上的平均排名 |
| `metrics.traffic_value_usd` | number \| null | 这些自然流量用广告来买每月大约多少美元 |

## 什么时候扣费

成功取到数据一次 $0.0465。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=seo.domains.competitors.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/seo/domains/competitors/list?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/seo/domains/competitors/list",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/seo/domains/competitors/list?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "seo.domains.competitors.list",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.0465"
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
        "id": "example.org",
        "platform": "seo",
        "url": "https://example.org",
        "metrics": {
          "shared_keywords": 3200,
          "average_position": 11.5,
          "keywords": 54000,
          "monthly_traffic": 210000,
          "traffic_value_usd": 90000
        }
      },
      {
        "rank": 2,
        "id": "example.net",
        "platform": "seo",
        "url": "https://example.net",
        "metrics": {
          "shared_keywords": 2300,
          "average_position": 12.5,
          "keywords": 54000,
          "monthly_traffic": 210000,
          "traffic_value_usd": 90000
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
    "endpoint": "seo.domains.competitors.list",
    "platform": "seo",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0465",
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
- [和竞品的关键词差距](https://feedmcp.com/zh/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0543
- [外链明细](https://feedmcp.com/zh/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0775
- [链接过来的网站](https://feedmcp.com/zh/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.062
- [外链锚文本](https://feedmcp.com/zh/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.062
- [关键词搜索量和难度（批量）](https://feedmcp.com/zh/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0698
- [长尾关键词](https://feedmcp.com/zh/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0698
- [AI 提问量](https://feedmcp.com/zh/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0558

## 常见问题

### 网站的搜索竞争对手接口多少钱？

成功取到数据一次 $0.0465。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

查网站传主域名，例如 nike.com，不要传子域名；查关键词传关键词，用 country 选国家。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `seo.domains.competitors.list`。

---

网页版: https://feedmcp.com/zh/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/seo/domains/competitors/list/](https://feedmcp.com/zh/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
