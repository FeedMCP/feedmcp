---
title: "PGY blogger follower profile API: $0.06 a call | FeedMCP"
description: "Who follows a blogger: gender, age, province, city, device and interests, with shares. $0.06 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/get/"
---
[Data APIs](../../../../../apis.md) / [Xiaohongshu (RedNote)](../../../../xiaohongshu.md)


# PGY blogger follower profile API

Who follows a blogger: gender, age, province, city, device and interests, with shares.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/xiaohongshu/pgy/creators/followers/get` |
| ID | `xiaohongshu.pgy.creators.followers.get` |
| Price | **$0.06** / call |
| Returns | A page of Breakdown objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> PGY gives shares only, so `value` is null.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | yes | The blogger’s Xiaohongshu user ID (after /profile/ in the link), or the link itself |

## Returned fields

`data.items` is a list of Breakdown objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `platform` | string | Platform |
| `dimension` | string | Dimension: gender, age, province, city, city_tier, device, interest, crowd (consumer groups) or content |
| `title` | string \| null | The platform's name for it, such as 年龄分布 |
| `summary` | string \| null | The one-line summary the platform gives |
| `items` | {label, value, share, tgi}[] | Count, share (0–1) and TGI (100 is average, above means stronger preference; Ocean Engine only) per item, largest first |

## When you are charged

$0.06 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=xiaohongshu.pgy.creators.followers.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/xiaohongshu/pgy/creators/followers/get?id=612722f1000000000101d7ec" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/xiaohongshu/pgy/creators/followers/get",
    params={"id": "612722f1000000000101d7ec"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/xiaohongshu/pgy/creators/followers/get?id=612722f1000000000101d7ec", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "xiaohongshu.pgy.creators.followers.get",
  "params": {
    "id": "612722f1000000000101d7ec"
  },
  "max_price": "0.06"
}
```

## Response

The data below is made up; the shape is the real one.

```json
{
  "code": "ok",
  "request_id": "req_7Qm2kXb9TzLp",
  "data": {
    "items": [
      {
        "platform": "xiaohongshu",
        "dimension": "gender",
        "title": "性别分布",
        "summary": null,
        "items": [
          {
            "label": "女",
            "value": null,
            "share": 0.85
          },
          {
            "label": "男",
            "value": null,
            "share": 0.15
          }
        ]
      },
      {
        "platform": "xiaohongshu",
        "dimension": "age",
        "title": "年龄分布",
        "summary": null,
        "items": [
          {
            "label": "25-34",
            "value": null,
            "share": 0.6
          },
          {
            "label": "18-24",
            "value": null,
            "share": 0.4
          }
        ]
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "xiaohongshu.pgy.creators.followers.get",
    "platform": "xiaohongshu",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.06",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Xiaohongshu (RedNote) endpoints

- [Xiaohongshu note](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03 ($0.07 / $0.10 on automatic fallback)
- [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03 ($0.07 / $0.10 on automatic fallback)
- [Xiaohongshu creator profile](https://feedmcp.com/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [Xiaohongshu creator notes](https://feedmcp.com/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [Xiaohongshu note search](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.04 ($0.05 / $0.07 / $0.09 / $0.10 / $0.12 on automatic fallback)
- [Xiaohongshu comment replies](https://feedmcp.com/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [Xiaohongshu account search](https://feedmcp.com/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [PGY blogger search](https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger profile](https://feedmcp.com/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger overview](https://feedmcp.com/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger note performance](https://feedmcp.com/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger daily figures](https://feedmcp.com/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger follower quality](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger follower history](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger notes](https://feedmcp.com/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY similar bloggers](https://feedmcp.com/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY note figures](https://feedmcp.com/apis/xiaohongshu/pgy/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY trending notes](https://feedmcp.com/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY keyword overview](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY keyword daily index](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY related keywords](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [Xiaohongshu shop product search](https://feedmcp.com/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [Xiaohongshu shop product](https://feedmcp.com/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [Xiaohongshu product reviews](https://feedmcp.com/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0086

## Questions

### How much does the PGY blogger follower profile endpoint cost?

$0.06 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A note ID is the part after /explore/ in a note link; a share link (xhslink.com) works too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `xiaohongshu.pgy.creators.followers.get`.

## Related answers & guides

- [Guide：Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Xiaohongshu (RedNote) API in Python (2026): No Cookies](https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/get/](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
