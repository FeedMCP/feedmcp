---
title: "和竞品的关键词差距 API：每次 $0.0543 | FeedMCP"
description: "拿你的网站和一个竞品比：竞品有排名而你没有的词，或者两边都有排名的词，最多 100 个，给竞品带来流量最多的在前，每个带搜索量、难度、每次点击的广告价、搜索意图和两边各排第几。 成功取到数据一次 $0.0543。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/seo/domains/keyword_gap/list/"
---
[数据接口](../../../../apis.md) / [SEO 关键词和外链](../../../seo.md)


# 和竞品的关键词差距 API

拿你的网站和一个竞品比：竞品有排名而你没有的词，或者两边都有排名的词，最多 100 个，给竞品带来流量最多的在前，每个带搜索量、难度、每次点击的广告价、搜索意图和两边各排第几。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/seo/domains/keyword_gap/list` |
| ID | `seo.domains.keyword_gap.list` |
| 价格 | **$0.0543** / 次 |
| 返回 | 一页 关键词对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `position`、`url` 是你的网站，`competitor_position`、`competitor_url` 是竞品。`type` 是 competitor_only 时你这边都是 null。竞品的品牌词也会在里面，先去掉再挑。没有数据时返回空列表，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `domain` | string | 是 | 你的网站，主域名，例如 nike.com |
| `competitor` | string | 是 | 竞品的网站，主域名，例如 adidas.com |
| `type` | `competitor_only` / `shared` | 否 | competitor_only 竞品有排名而你没有的词、shared 两边都有排名的词，默认 `competitor_only` |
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
| `intents` | string[] | 搜索意图：informational 找资料、navigational 找某个网站、commercial 比较选购、transactional 要下单 |
| `position` | number \| null | 你查的网站在自然结果里排第几；没有排名时为 null |
| `url` | string \| null | 排名的网页 |
| `competitor_position / competitor_url / competitor_traffic` | number \| string \| null | 竞品排第几、哪个网页在排名、这个词每月大约给它带来多少访问 |

## 什么时候扣费

成功取到数据一次 $0.0543。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=seo.domains.keyword_gap.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/seo/domains/keyword_gap/list?domain=nike.com&competitor=adidas.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/seo/domains/keyword_gap/list",
    params={"domain": "nike.com","competitor": "adidas.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/seo/domains/keyword_gap/list?domain=nike.com&competitor=adidas.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "seo.domains.keyword_gap.list",
  "params": {
    "domain": "nike.com",
    "competitor": "adidas.com"
  },
  "max_price": "0.0543"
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
        "keyword": "ultralight tent",
        "country": "US",
        "volume": 22000,
        "difficulty": 30,
        "cpc_usd": 0.8,
        "competition_level": "high",
        "intents": [
          "commercial"
        ],
        "position": null,
        "url": null,
        "competitor_position": 1,
        "competitor_url": "https://example.org/ultralight-tent",
        "competitor_traffic": 3100
      },
      {
        "platform": "seo",
        "keyword": "hiking poles",
        "country": "US",
        "volume": 18000,
        "difficulty": 30,
        "cpc_usd": 0.8,
        "competition_level": "high",
        "intents": [
          "commercial"
        ],
        "position": null,
        "url": null,
        "competitor_position": 2,
        "competitor_url": "https://example.org/hiking-poles",
        "competitor_traffic": 3100
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "seo.domains.keyword_gap.list",
    "platform": "seo",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0543",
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
- [外链明细](https://feedmcp.com/zh/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0775
- [链接过来的网站](https://feedmcp.com/zh/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.062
- [外链锚文本](https://feedmcp.com/zh/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.062
- [关键词搜索量和难度（批量）](https://feedmcp.com/zh/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0698
- [长尾关键词](https://feedmcp.com/zh/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0698
- [AI 提问量](https://feedmcp.com/zh/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0558

## 常见问题

### 和竞品的关键词差距接口多少钱？

成功取到数据一次 $0.0543。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

查网站传主域名，例如 nike.com，不要传子域名；查关键词传关键词，用 country 选国家。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `seo.domains.keyword_gap.list`。

---

网页版: https://feedmcp.com/zh/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/seo/domains/keyword_gap/list/](https://feedmcp.com/zh/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
