---
title: "Kuaishou trending API: $0.003 a call | FeedMCP"
description: "Kuaishou trending terms and their heat right now. $0.003 per call that returns the list. An empty list (the platform did not answer), platform errors and timeouts are free; just retry."
canonical: "https://feedmcp.com/apis/kuaishou/trends/list/"
---
[Data APIs](../../../apis.md) / [Kuaishou](../../kuaishou.md)


# Kuaishou trending API

Kuaishou trending terms and their heat right now.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/kuaishou/trends/list` |
| ID | `kuaishou.trends.list` |
| Price | **$0.003** / call |
| Returns | A page of Trend objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

## Parameters

No parameters.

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

$0.003 per call that returns the list. An empty list (the platform did not answer), platform errors and timeouts are free; just retry.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=kuaishou.trends.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/kuaishou/trends/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/kuaishou/trends/list",
    params={},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/kuaishou/trends/list", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "kuaishou.trends.list",
  "params": {},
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
    "items": [
      {
        "rank": 0,
        "platform": "kuaishou",
        "keyword": "露营季开启",
        "heat": null,
        "label": "置顶",
        "url": "https://www.kuaishou.com/search/video?searchKey=%E9%9C%B2%E8%90%A5%E5%AD%A3%E5%BC%80%E5%90%AF"
      },
      {
        "rank": 1,
        "platform": "kuaishou",
        "keyword": "初雪",
        "heat": 13122722,
        "label": null,
        "url": "https://www.kuaishou.com/search/video?searchKey=%E5%88%9D%E9%9B%AA"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "kuaishou.trends.list",
    "platform": "kuaishou",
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

## Other Kuaishou endpoints

- [Kuaishou video search](https://feedmcp.com/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [Kuaishou video](https://feedmcp.com/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Kuaishou video comments](https://feedmcp.com/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Kuaishou profile](https://feedmcp.com/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [Kuaishou account videos](https://feedmcp.com/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [Kuaishou Shop best sellers](https://feedmcp.com/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Kuaishou comment replies](https://feedmcp.com/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Kuaishou account search](https://feedmcp.com/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03

## Questions

### How much does the Kuaishou trending endpoint cost?

$0.003 per call that returns the list. An empty list (the platform did not answer), platform errors and timeouts are free; just retry.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A video ID is the 3x… code after photoId= in a share link; an account is the numeric user ID (author.id in a video).

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `kuaishou.trends.list`.

## Related answers & guides

- [MediaCrawler keeps breaking or requiring login—what is a reliable API alternative?](https://feedmcp.com/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/kuaishou/trends/list/](https://feedmcp.com/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
