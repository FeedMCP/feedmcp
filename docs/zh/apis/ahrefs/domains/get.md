---
title: "Ahrefs 网站概况 API：每次 $0.0116 | FeedMCP"
description: "一个网站的 Ahrefs 数据：域名评分 DR、每月自然流量、这些流量值多少广告费、外链数和有多少个网站链接过来。 成功取到数据一次 $0.0116。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/ahrefs/domains/get/"
---
[数据接口](../../../apis.md) / [Ahrefs](../../ahrefs.md)


# Ahrefs 网站概况 API

一个网站的 Ahrefs 数据：域名评分 DR、每月自然流量、这些流量值多少广告费、外链数和有多少个网站链接过来。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/ahrefs/domains/get` |
| ID | `ahrefs.domains.get` |
| 价格 | **$0.0116** / 次 |
| 返回 | 一个 网站对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 流量是 Ahrefs 的估算，和 Semrush、Similarweb 的数字对不上，比较时用同一家的。没有这个网站时返回 404，不收费。一般 3–10 秒。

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
| `metrics.domain_rating` | number \| null | Ahrefs 域名评分 DR，0–100 |
| `metrics.monthly_traffic` | number \| null | 每月自然搜索流量（估算） |
| `metrics.traffic_value_usd` | number \| null | 这些自然流量用广告来买每月大约多少美元 |
| `metrics.backlinks` | number \| null | 外链数 |
| `metrics.referring_domains` | number \| null | 有多少个网站链接过来 |

## 什么时候扣费

成功取到数据一次 $0.0116。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=ahrefs.domains.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/ahrefs/domains/get?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/ahrefs/domains/get",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/ahrefs/domains/get?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "ahrefs.domains.get",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.0116"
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
      "platform": "ahrefs",
      "url": "https://example.com",
      "metrics": {
        "domain_rating": 72,
        "monthly_traffic": 120000,
        "traffic_value_usd": 38000,
        "backlinks": 45000,
        "referring_domains": 3200
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "ahrefs.domains.get",
    "platform": "ahrefs",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0116",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## Ahrefs的其他接口

- [Ahrefs 外链](https://feedmcp.com/zh/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0233
- [Ahrefs 关键词难度](https://feedmcp.com/zh/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0124
- [Ahrefs 关键词建议](https://feedmcp.com/zh/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0086

## 常见问题

### Ahrefs 网站概况接口多少钱？

成功取到数据一次 $0.0116。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

查网站传域名，例如 nike.com；查关键词传关键词，用 country 选国家。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `ahrefs.domains.get`。

---

网页版: https://feedmcp.com/zh/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/ahrefs/domains/get/](https://feedmcp.com/zh/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
