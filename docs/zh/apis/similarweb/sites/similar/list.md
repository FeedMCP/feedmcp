---
title: "Similarweb 同类网站 API：每次 $0.003 | FeedMCP"
description: "和一个网站最像的网站，最多 20 个：域名、相似度、月访问量、类目、在主要国家的排名和网站介绍，用来找竞品。 成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/similarweb/sites/similar/list/"
---
[数据接口](../../../../apis.md) / [Similarweb](../../../similarweb.md)


# Similarweb 同类网站 API

和一个网站最像的网站，最多 20 个：域名、相似度、月访问量、类目、在主要国家的排名和网站介绍，用来找竞品。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/similarweb/sites/similar/list` |
| ID | `similarweb.sites.similar.list` |
| 价格 | **$0.003** / 次 |
| 返回 | 一页 网站对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 访问量用的是另一套估算，和流量概况里的数字对不上，只拿来在这份名单里互相比较。访问量小的网站常常没有同类网站，返回 404，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `domain` | string | 是 | 网站域名，例如 nike.com；也可以传这个网站的链接。子域名单独统计，开头的 www. 会去掉 |

## 返回字段

`data.items` 是一组「网站」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `rank` | number | 名次：同类网站里 1 是最像的，竞争对手和来源网站按返回顺序 |
| `id` | string | 域名，可以直接传给其他查网站的接口 |
| `platform` | string | 数据来自哪里：similarweb、ahrefs、semrush、seo |
| `url` | string | 网站链接 |
| `name` | string \| null | 公司或网站名（同类网站里是 null） |
| `description` | string \| null | 网站介绍 |
| `category` | string \| null | 类目，英文，例如 lifestyle/fashion_and_apparel |
| `similarity` | number \| null | 相似度，0–1，越大越像 |
| `metrics.monthly_visits` | number \| null | 一个月的访问次数（估算） |
| `metrics.country_rank` | number \| null | 在它访问量最大的那个国家的排名 |

## 什么时候扣费

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=similarweb.sites.similar.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/similarweb/sites/similar/list?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/similarweb/sites/similar/list",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/similarweb/sites/similar/list?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "similarweb.sites.similar.list",
  "params": {
    "domain": "nike.com"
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
        "id": "example.org",
        "platform": "similarweb",
        "url": "https://example.org",
        "name": null,
        "description": "Tents, backpacks and hiking boots.",
        "category": "sports/climbing_and_hiking",
        "similarity": 0.8,
        "metrics": {
          "monthly_visits": 800000,
          "country_rank": 5000
        }
      },
      {
        "rank": 2,
        "id": "example.net",
        "platform": "similarweb",
        "url": "https://example.net",
        "name": null,
        "description": "Tents, backpacks and hiking boots.",
        "category": "sports/climbing_and_hiking",
        "similarity": 0.7,
        "metrics": {
          "monthly_visits": 600000,
          "country_rank": 6000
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
    "endpoint": "similarweb.sites.similar.list",
    "platform": "similarweb",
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

## Similarweb的其他接口

- [Similarweb 网站流量](https://feedmcp.com/zh/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Similarweb 网站受众](https://feedmcp.com/zh/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### Similarweb 同类网站接口多少钱？

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

传网站域名，例如 nike.com；也可以直接传这个网站的任意链接。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `similarweb.sites.similar.list`。

---

网页版: https://feedmcp.com/zh/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/similarweb/sites/similar/list/](https://feedmcp.com/zh/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
