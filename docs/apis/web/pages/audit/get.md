---
title: "Web page SEO audit API: $0.003 a call | FeedMCP"
description: "Check the SEO of one web page: whether it can be indexed, title and description, canonical, h1, image alt text, link counts, structured data, social cards, hreflang, and whether robots.txt blocks Google or the crawlers of ChatGPT, Claude and Perplexity, with a list of issues by severity. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/web/pages/audit/get/"
---
[Data APIs](../../../../apis.md) / [Web Page Checks](../../../web.md)


# Web page SEO audit API

Check the SEO of one web page: whether it can be indexed, title and description, canonical, h1, image alt text, link counts, structured data, social cards, hreflang, and whether robots.txt blocks Google or the crawlers of ChatGPT, Claude and Perplexity, with a list of issues by severity.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/web/pages/audit/get` |
| ID | `web.pages.audit.get` |
| Price | **$0.003** / call |
| Returns | One Page audit object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> It reads the HTML the server returns and does not run JavaScript, which is also what most AI crawlers see. One page per call; it does not follow links through the site. A site that blocks automated visits or needs a login returns 400 and a missing page returns 404, both free of charge.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `url` | string | yes | Full address of the page. It has to be public: no IP addresses, ports or pages behind a login |

## Returned fields

`data.item` is one Page audit object, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | The address that finally opened |
| `platform` | string | Always web |
| `url / final_url` | string | The address you passed and the one it ended on |
| `redirects` | {url, status}[] | Addresses it redirected through |
| `response_ms` | number | Milliseconds until the page started to arrive, measured from our servers |
| `html_bytes` | number | Size of the HTML in bytes |
| `indexable` | boolean \| null | Whether search engines may index it; null when robots.txt cannot be read |
| `issues` | object[] | Issues found, worst first: code, level (error, warning or notice), message, message_zh (Chinese) and count |
| `title / description` | string \| null | Title and meta description |
| `canonical` | string \| null | Canonical address |
| `lang` | string \| null | Language the page declares |
| `h1` | string[] | The h1 headings |
| `headings` | object | How many headings of each level, h1 to h6 |
| `word_count` | number | Words in the text; Chinese and Japanese are counted by character |
| `images` | {total, missing_alt} | Images, and how many have no alt text |
| `links` | {internal, external, nofollow} | Internal, external and nofollow links |
| `structured_data` | string[] | Types of structured data (JSON-LD), such as Product or FAQPage |
| `open_graph / twitter_card` | object / string \| null | Card details used when the link is shared |
| `hreflang` | {lang, url}[] | Addresses of other language versions |
| `robots_directives` | string[] | What the page tells search engines, such as index, follow |
| `robots_txt` | object \| null | found, sitemaps and crawlers, with allowed for each crawler on this page; null when it cannot be read |

## When you are charged

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=web.pages.audit.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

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

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "web.pages.audit.get",
  "params": {
    "url": "https://www.example.com/"
  },
  "max_price": "0.003"
}
```

## Response

The data below is made up; the shape is the real one.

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

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Web Page Checks endpoints

- [Web page speed test](https://feedmcp.com/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0155

## Questions

### How much does the Web page SEO audit endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

Pass the full address of a page, such as https://www.example.com/blog.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `web.pages.audit.get`.

---

HTML version: https://feedmcp.com/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/web/pages/audit/get/](https://feedmcp.com/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
