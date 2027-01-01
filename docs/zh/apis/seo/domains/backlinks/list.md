---
title: "外链明细 API：每次 $0.0775 | FeedMCP"
description: "谁链接到一个网站或一个网页：最多 100 个来源网站，每个列一条链接，带来源网页、链接文字、是不是 dofollow、第一次和最近一次发现的时间、来源网站有多强和垃圾分。 查成一次 $0.0775，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/seo/domains/backlinks/list/"
---
[数据接口](../../../../apis.md) / [SEO 关键词和外链](../../../seo.md)


# 外链明细 API

谁链接到一个网站或一个网页：最多 100 个来源网站，每个列一条链接，带来源网页、链接文字、是不是 dofollow、第一次和最近一次发现的时间、来源网站有多强和垃圾分。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/seo/domains/backlinks/list` |
| ID | `seo.domains.backlinks.list` |
| 价格 | **$0.0775** / 次 |
| 返回 | 一页 外链对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `domain` 和 `url` 传一个。每个来源网站只列一条链接，`links_from_domain` 是它一共有多少条。没有下一页。只想看个大概，`ahrefs.domains.backlinks.list` 更便宜。没有数据也算一次调用，照常收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `domain` | string | <span class="nw">二选一</span> | 网站域名，例如 nike.com：查链接到整个网站的 |
| `url` | string | <span class="nw">二选一</span> | 一个网页的完整网址：只查链接到这一页的 |

## 返回字段

`data.items` 是一组「外链」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `source_url / source_title` | string / string \| null | 链接所在的网页和它的标题 |
| `source_domain` | string \| null | 来源网站的域名 |
| `target_url` | string \| null | 指向哪个网页 |
| `anchor` | string \| null | 链接文字；图片链接多半为 null |
| `platform` | string | 数据来自哪里：ahrefs 或 seo |
| `domain_rank / page_rank` | number \| null | 来源网站、来源网页有多强，0–1000 |
| `links_from_domain` | number \| null | 这个网站一共有多少条链接指过来，这里只列一条 |
| `dofollow` | boolean \| null | 是不是 dofollow（会传递权重） |
| `link_type` | string \| null | anchor 文字链接、image 图片、redirect 跳转、canonical 标准网址、other 其他 |
| `spam_score` | number \| null | 来源网页的垃圾分，0–100，越高越可疑 |
| `language / country` | string \| null | 来源网页的语言和国家 |
| `first_seen_at / last_seen_at` | string \| null | 第一次和最近一次发现这条链接的时间，ISO 8601 |

## 什么时候扣费

查成一次 $0.0775，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=seo.domains.backlinks.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/seo/domains/backlinks/list?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/seo/domains/backlinks/list",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/seo/domains/backlinks/list?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "seo.domains.backlinks.list",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.0775"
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
        "source_url": "https://www.example.org/gear-guide",
        "source_title": "Gear guide",
        "source_domain": "example.org",
        "target_url": "https://example.com/",
        "anchor": "Example Outdoor",
        "domain_rank": 525,
        "page_rank": 456,
        "links_from_domain": 7,
        "dofollow": true,
        "link_type": "anchor",
        "spam_score": 2,
        "language": "en",
        "country": "US",
        "first_seen_at": "2025-04-18T08:49:57.000Z",
        "last_seen_at": "2025-11-18T11:34:41.000Z"
      },
      {
        "platform": "seo",
        "source_url": "https://www.example.net/gear-guide",
        "source_title": "Gear guide",
        "source_domain": "example.net",
        "target_url": "https://example.com/",
        "anchor": "Example Outdoor",
        "domain_rank": 525,
        "page_rank": 456,
        "links_from_domain": 6,
        "dofollow": false,
        "link_type": "anchor",
        "spam_score": 2,
        "language": "en",
        "country": "US",
        "first_seen_at": "2025-04-18T08:49:57.000Z",
        "last_seen_at": "2025-11-18T11:34:41.000Z"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "seo.domains.backlinks.list",
    "platform": "seo",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0775",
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
- [链接过来的网站](https://feedmcp.com/zh/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.062
- [外链锚文本](https://feedmcp.com/zh/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.062
- [关键词搜索量和难度（批量）](https://feedmcp.com/zh/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0698
- [长尾关键词](https://feedmcp.com/zh/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0698
- [AI 提问量](https://feedmcp.com/zh/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0558

## 常见问题

### 外链明细接口多少钱？

查成一次 $0.0775，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

查网站传主域名，例如 nike.com，不要传子域名；查关键词传关键词，用 country 选国家。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `seo.domains.backlinks.list`。

---

网页版: https://feedmcp.com/zh/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/seo/domains/backlinks/list/](https://feedmcp.com/zh/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
