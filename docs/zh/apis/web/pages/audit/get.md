---
title: "网页 SEO 体检 API：每次 $0.003 | FeedMCP"
description: "检查一个网页的 SEO：能不能被收录、标题和描述、标准网址、h1、图片替代文字、内外链数量、结构化数据、分享卡片、多语言标记，以及 robots.txt 有没有拦住 Google 和 ChatGPT、Claude、Perplexity 的爬虫，并按轻重列出问题。 成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/web/pages/audit/get/"
---
[数据接口](../../../../apis.md) / [网页检测](../../../web.md)


# 网页 SEO 体检 API

检查一个网页的 SEO：能不能被收录、标题和描述、标准网址、h1、图片替代文字、内外链数量、结构化数据、分享卡片、多语言标记，以及 robots.txt 有没有拦住 Google 和 ChatGPT、Claude、Perplexity 的爬虫，并按轻重列出问题。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/web/pages/audit/get` |
| ID | `web.pages.audit.get` |
| 价格 | **$0.003** / 次 |
| 返回 | 一个 网页体检对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 只看服务器返回的网页源码，不运行网页里的 JavaScript，和多数 AI 爬虫看到的一样。一次查一页，不会顺着链接查整个网站。网站拦截自动访问或要登录时返回 400，网页不存在返回 404，都不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `url` | string | 是 | 网页的完整网址。要是公开的网页，不支持 IP、带端口的地址和要登录的网页 |

## 返回字段

`data.item` 是一个「网页体检」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 最后打开的网址 |
| `platform` | string | 固定是 web |
| `url / final_url` | string | 你传的网址和跳转后的网址 |
| `redirects` | {url, status}[] | 中间跳转过哪些网址 |
| `response_ms` | number | 多久开始返回网页，毫秒（从我们的服务器访问） |
| `html_bytes` | number | 网页源码多大，字节 |
| `indexable` | boolean \| null | 搜索引擎能不能收录；读不到 robots.txt 时为 null |
| `issues` | object[] | 发现的问题，重的在前：code 编号、level（error 严重、warning 要改、notice 提醒）、message 英文说明、message_zh 中文说明、count 有几处 |
| `title / description` | string \| null | 标题和网页描述 |
| `canonical` | string \| null | 标准网址 |
| `lang` | string \| null | 网页写明的语言 |
| `h1` | string[] | 主标题 |
| `headings` | object | 各级标题各有几个：h1 到 h6 |
| `word_count` | number | 正文字数：中文、日文按字算，其他按词算 |
| `images` | {total, missing_alt} | 图片数，以及多少张没写替代文字 |
| `links` | {internal, external, nofollow} | 站内链接、站外链接和带 nofollow 的链接数 |
| `structured_data` | string[] | 结构化数据（JSON-LD）的类型，例如 Product、FAQPage |
| `open_graph / twitter_card` | object / string \| null | 分享到社交平台时的卡片信息 |
| `hreflang` | {lang, url}[] | 其他语言版本的网址 |
| `robots_directives` | string[] | 网页给搜索引擎的指令原文，例如 index, follow |
| `robots_txt` | object \| null | found 有没有这个文件、sitemaps 写了哪些站点地图、crawlers 各家爬虫能不能读这一页（allowed）；读不到时为 null |

## 什么时候扣费

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=web.pages.audit.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/web/pages/audit/get?url=https%3A%2F%2Fwww.example.com%2F" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/web/pages/audit/get",
    params={"url": "https://www.example.com/"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/web/pages/audit/get?url=https%3A%2F%2Fwww.example.com%2F", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "web.pages.audit.get",
  "params": {
    "url": "https://www.example.com/"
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
    "item": {
      "id": "https://www.example.com/",
      "platform": "web",
      "url": "https://www.example.com/",
      "final_url": "https://www.example.com/",
      "redirects": [],
      "response_ms": 180,
      "html_bytes": 24000,
      "indexable": true,
      "issues": [
        {
          "code": "images_missing_alt",
          "level": "notice",
          "message": "Some images have no alt text.",
          "message_zh": "有图片没写替代文字（alt）。",
          "count": 3
        },
        {
          "code": "ai_crawlers_blocked",
          "level": "notice",
          "message": "robots.txt blocks some AI crawlers, so those AIs cannot read this page.",
          "message_zh": "robots.txt 拦住了部分 AI 爬虫，这些 AI 读不到这个网页。",
          "count": 1
        }
      ],
      "title": "Example Outdoor: tents and backpacks",
      "description": "Tents, backpacks and boots for weekend hikes.",
      "canonical": "https://www.example.com/",
      "lang": "en",
      "h1": [
        "Gear for weekend hikes"
      ],
      "headings": {
        "h1": 1,
        "h2": 6,
        "h3": 12,
        "h4": 0,
        "h5": 0,
        "h6": 0
      },
      "word_count": 640,
      "images": {
        "total": 20,
        "missing_alt": 3
      },
      "links": {
        "internal": 48,
        "external": 5,
        "nofollow": 1
      },
      "structured_data": [
        "Organization",
        "WebSite"
      ],
      "open_graph": {
        "title": "Example Outdoor",
        "image": "https://www.example.com/og.jpg"
      },
      "twitter_card": "summary_large_image",
      "hreflang": [],
      "robots_directives": [
        "index, follow"
      ],
      "robots_txt": {
        "found": true,
        "sitemaps": [
          "https://www.example.com/sitemap.xml"
        ],
        "crawlers": [
          {
            "name": "Googlebot",
            "allowed": true
          },
          {
            "name": "Bingbot",
            "allowed": true
          },
          {
            "name": "GPTBot",
            "allowed": false
          },
          {
            "name": "OAI-SearchBot",
            "allowed": true
          },
          {
            "name": "ClaudeBot",
            "allowed": true
          },
          {
            "name": "Claude-SearchBot",
            "allowed": true
          },
          {
            "name": "PerplexityBot",
            "allowed": true
          },
          {
            "name": "Google-Extended",
            "allowed": true
          }
        ]
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "web.pages.audit.get",
    "platform": "web",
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

## 网页检测的其他接口

- [网页测速](https://feedmcp.com/zh/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0155

## 常见问题

### 网页 SEO 体检接口多少钱？

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

传网页的完整网址，例如 https://www.example.com/blog。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `web.pages.audit.get`。

---

网页版: https://feedmcp.com/zh/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/web/pages/audit/get/](https://feedmcp.com/zh/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
