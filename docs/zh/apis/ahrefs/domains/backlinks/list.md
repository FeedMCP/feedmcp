---
title: "Ahrefs 外链 API：每次 $0.0233 | FeedMCP"
description: "链接到一个网站的前 20 条外链：来源网页和标题、指向哪个网页、链接文字，以及来源网站的 DR。 查成一次 $0.0233，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/ahrefs/domains/backlinks/list/"
---
[数据接口](../../../../apis.md) / [Ahrefs](../../../ahrefs.md)


# Ahrefs 外链 API

链接到一个网站的前 20 条外链：来源网页和标题、指向哪个网页、链接文字，以及来源网站的 DR。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/ahrefs/domains/backlinks/list` |
| ID | `ahrefs.domains.backlinks.list` |
| 价格 | **$0.0233** / 次 |
| 返回 | 一页 外链对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 只有前 20 条，没有下一页，来源网站 DR 高的多半在前。要更多条、要看是不是 dofollow 和什么时候发现的，用 `seo.domains.backlinks.list`。没有数据也算一次调用，照常收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `domain` | string | 是 | 网站域名，例如 nike.com；也可以传这个网站的链接。子域名单独统计，开头的 www. 会去掉 |

## 返回字段

`data.items` 是一组「外链」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `source_url / source_title` | string / string \| null | 链接所在的网页和它的标题 |
| `source_domain` | string \| null | 来源网站的域名 |
| `target_url` | string \| null | 指向哪个网页 |
| `anchor` | string \| null | 链接文字；图片链接多半为 null |
| `platform` | string | 数据来自哪里：ahrefs 或 seo |
| `domain_rating` | number \| null | 来源网站的 DR，0–100 |

## 什么时候扣费

查成一次 $0.0233，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=ahrefs.domains.backlinks.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/ahrefs/domains/backlinks/list?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/ahrefs/domains/backlinks/list",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/ahrefs/domains/backlinks/list?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "ahrefs.domains.backlinks.list",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.0233"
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
        "platform": "ahrefs",
        "source_url": "https://www.example.org/gear-guide",
        "source_title": "Gear guide",
        "source_domain": "example.org",
        "target_url": "https://example.com/",
        "anchor": "Example Outdoor",
        "domain_rating": 80
      },
      {
        "platform": "ahrefs",
        "source_url": "https://www.example.net/gear-guide",
        "source_title": "Gear guide",
        "source_domain": "example.net",
        "target_url": "https://example.com/",
        "anchor": "Example Outdoor",
        "domain_rating": 70
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "ahrefs.domains.backlinks.list",
    "platform": "ahrefs",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0233",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## Ahrefs的其他接口

- [Ahrefs 网站概况](https://feedmcp.com/zh/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0116
- [Ahrefs 关键词难度](https://feedmcp.com/zh/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0124
- [Ahrefs 关键词建议](https://feedmcp.com/zh/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0086

## 常见问题

### Ahrefs 外链接口多少钱？

查成一次 $0.0233，没有数据也算一次（查了就有成本）。参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

查网站传域名，例如 nike.com；查关键词传关键词，用 country 选国家。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `ahrefs.domains.backlinks.list`。

---

网页版: https://feedmcp.com/zh/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/ahrefs/domains/backlinks/list/](https://feedmcp.com/zh/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
