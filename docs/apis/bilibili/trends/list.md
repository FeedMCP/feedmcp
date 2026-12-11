---
title: "Bilibili trending searches API: $0.002 a call | FeedMCP"
description: "Bilibili trending search terms right now. $0.002 per call that returns the list. An empty list (the platform did not answer), platform errors and timeouts are free; just retry."
canonical: "https://feedmcp.com/apis/bilibili/trends/list/"
---
[Data APIs](../../../apis.md) / [Bilibili](../../bilibili.md)


# Bilibili trending searches API

Bilibili trending search terms right now.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/bilibili/trends/list` |
| ID | `bilibili.trends.list` |
| Price | **$0.002** / call |
| Returns | A page of Trend objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Items per page, default 20, at most 50 |

## Returned fields

`data.items` is a list of Trend objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `rank` | number | Rank; 0 means pinned |
| `platform` | string | Platform |
| `keyword` | string | Term |
| `heat` | number \| null | Heat (each platform counts its own way) |
| `label` | string \| null | Label, such as pinned or hot |
| `url` | string \| null | Search link on the platform |

## When you are charged

$0.002 per call that returns the list. An empty list (the platform did not answer), platform errors and timeouts are free; just retry.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=bilibili.trends.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/bilibili/trends/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/bilibili/trends/list",
    params={},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/bilibili/trends/list", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "bilibili.trends.list",
  "params": {},
  "max_price": "0.002"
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
        "rank": 1,
        "platform": "bilibili",
        "keyword": "初雪来了",
        "heat": null,
        "label": null,
        "url": "https://search.bilibili.com/all?keyword=%E5%88%9D%E9%9B%AA"
      },
      {
        "rank": 2,
        "platform": "bilibili",
        "keyword": "露营",
        "heat": null,
        "label": null,
        "url": "https://search.bilibili.com/all?keyword=%E9%9C%B2%E8%90%A5"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "bilibili.trends.list",
    "platform": "bilibili",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "207c855a0b600595",
    "billing": {
      "charged": true,
      "amount": "0.002",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Bilibili endpoints

- [Bilibili video](https://feedmcp.com/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002
- [Bilibili video comments](https://feedmcp.com/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002
- [Bilibili uploader profile](https://feedmcp.com/apis/bilibili/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002
- [Bilibili uploader videos](https://feedmcp.com/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002
- [Bilibili video search](https://feedmcp.com/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Bilibili comment replies](https://feedmcp.com/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002
- [Bilibili account search](https://feedmcp.com/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002

## Questions

### How much does the Bilibili trending searches endpoint cost?

$0.002 per call that returns the list. An empty list (the platform did not answer), platform errors and timeouts are free; just retry.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

Videos take the BV ID; users take the UID after space.bilibili.com/.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page, up to 50 a page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `bilibili.trends.list`.

## Related answers & guides

- [Guide：Does Bilibili Have an API? Python Guide for Video Search, Coins, Favorites & Comments (2026)](https://feedmcp.com/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can AI read Bilibili videos, comments, creator uploads and trending charts?](https://feedmcp.com/answers/can-ai-read-bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export Bilibili video comments and nested replies?](https://feedmcp.com/answers/export-bilibili-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/bilibili/trends/list/](https://feedmcp.com/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
