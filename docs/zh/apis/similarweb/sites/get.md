---
title: "Similarweb 网站流量 API：每次 $0.006 | FeedMCP"
description: "一个网站的流量估算：月访问量、跳出率、每次看几页、平均停留多久、全球和国家排名、前 5 个国家占比、前三大流量来源、社交来源、带来流量的搜索词、同类网站和公司信息。 成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/similarweb/sites/get/"
---
[数据接口](../../../apis.md) / [Similarweb](../../similarweb.md)


# Similarweb 网站流量 API

一个网站的流量估算：月访问量、跳出率、每次看几页、平均停留多久、全球和国家排名、前 5 个国家占比、前三大流量来源、社交来源、带来流量的搜索词、同类网站和公司信息。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/similarweb/sites/get` |
| ID | `similarweb.sites.get` |
| 价格 | **$0.006** / 次 |
| 返回 | 一个 网站对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 数字都是 Similarweb 的估算，`month` 是哪个月的。一般 10–15 秒，超时时间建议设 60 秒。`traffic_sources` 是前三名，平台多半只公开第一名的占比。没有数据的网站和不存在的域名返回 404，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `domain` | string | 是 | 网站域名，例如 nike.com；也可以传这个网站的链接。子域名单独统计，开头的 www. 会去掉 |

## 返回字段

`data.item` 是一个「网站」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 域名，可以直接传给其他查网站的接口 |
| `platform` | string | 数据来自哪里：similarweb、ahrefs、semrush、seo |
| `url` | string | 网站链接 |
| `name` | string \| null | 公司或网站名（同类网站里是 null） |
| `description` | string \| null | 网站介绍 |
| `category` | string \| null | 类目，英文，例如 lifestyle/fashion_and_apparel |
| `month` | string \| null | 哪个月的数据，YYYY-MM |
| `metrics.monthly_visits` | number \| null | 一个月的访问次数（估算） |
| `metrics.bounce_rate` | number \| null | 跳出率，0–1：只看一页就走的占多少 |
| `metrics.pages_per_visit` | number \| null | 每次访问看几页 |
| `metrics.avg_visit_seconds` | number \| null | 平均每次停留多少秒 |
| `metrics.global_rank` | number \| null | 全球排名 |
| `metrics.country_rank` | number \| null | 在它访问量最大的那个国家的排名 |
| `metrics.category_rank` | number \| null | 在同类目里的排名 |
| `top_countries` | {country, share}[] | 访问最多的几个国家和占比（0–1） |
| `traffic_sources` | {source, share}[] | 流量来源前三名，从多到少：direct 直接访问、organic 自然搜索、paid 付费搜索、referrals 外链、social_organic 社交、mail 邮件、gen_ai AI 等。占比多半只公开第一名的，其他为 null |
| `social_sources` | {name, share}[] | 社交流量里各平台的占比（0–1） |
| `top_keywords` | string[] | 带来流量最多的搜索词 |
| `similar_sites` | string[] | 同类网站的域名，最多 10 个 |
| `company` | object \| null | 公司信息：name、founded 成立年份、employees_min / employees_max 员工数区间、country、city |

## 什么时候扣费

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=similarweb.sites.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/similarweb/sites/get?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/similarweb/sites/get",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/similarweb/sites/get?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "similarweb.sites.get",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.006"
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
      "id": "example.com",
      "platform": "similarweb",
      "url": "https://example.com",
      "name": "Example Outdoor",
      "description": "Outdoor gear and clothing for hiking, camping and climbing.",
      "category": "sports/climbing_and_hiking",
      "month": "2026-11",
      "metrics": {
        "monthly_visits": 1234567,
        "bounce_rate": 0.4,
        "pages_per_visit": 4.5,
        "avg_visit_seconds": 150,
        "global_rank": 12000,
        "country_rank": 3400,
        "category_rank": 56
      },
      "top_countries": [
        {
          "country": "US",
          "share": 0.6
        },
        {
          "country": "CA",
          "share": 0.12
        }
      ],
      "traffic_sources": [
        {
          "source": "direct",
          "share": 0.35
        },
        {
          "source": "organic",
          "share": null
        },
        {
          "source": "social_organic",
          "share": null
        }
      ],
      "social_sources": [
        {
          "name": "YouTube",
          "share": 0.5
        },
        {
          "name": "Facebook",
          "share": 0.3
        }
      ],
      "top_keywords": [
        "hiking backpack",
        "camping tent"
      ],
      "similar_sites": [
        "example.org",
        "example.net"
      ],
      "company": {
        "name": "Example Outdoor",
        "founded": 2012,
        "employees_min": 51,
        "employees_max": 200,
        "country": "US",
        "city": "Denver"
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "similarweb.sites.get",
    "platform": "similarweb",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.006",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## Similarweb的其他接口

- [Similarweb 同类网站](https://feedmcp.com/zh/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Similarweb 网站受众](https://feedmcp.com/zh/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### Similarweb 网站流量接口多少钱？

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

传网站域名，例如 nike.com；也可以直接传这个网站的任意链接。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `similarweb.sites.get`。

---

网页版: https://feedmcp.com/zh/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/similarweb/sites/get/](https://feedmcp.com/zh/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
