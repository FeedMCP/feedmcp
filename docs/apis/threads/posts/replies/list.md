---
title: "Threads post replies API: $0.006 a call | FeedMCP"
description: "The first batch of replies under a post: text, time, author and likes. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/threads/posts/replies/list/"
---
[Data APIs](../../../../apis.md) / [Threads](../../../threads.md)


# Threads post replies API

The first batch of replies under a post: text, time, author and likes.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/threads/posts/replies/list` |
| ID | `threads.posts.replies.list` |
| Price | **$0.006** / call |
| Returns | A page of Comment objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Returns the first batch of replies (usually 15–20); further pages are not available yet.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `url` | string | <span class="nw">one of</span> | Post link |
| `id` | string | <span class="nw">one of</span> | Post code |

## Returned fields

`data.items` is a list of Comment objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Comment ID |
| `platform` | string | Platform |
| `text` | string \| null | Comment text |
| `created_at` | string \| null | Posted at, ISO 8601, UTC |
| `author.id` | string \| null | Commenter ID (none for WeChat comments) |
| `author.name` | string \| null | Commenter name |
| `likes` | number \| null | Likes (score on Reddit, reactions on Facebook) |
| `reply_count` | number \| null | Replies |
| `replies_token` | string \| null | Token for this comment’s replies (YouTube only; pass it to the replies endpoint) |
| `rating` | number \| null | Stars, 1–5 (product reviews only) |
| `variant` | string \| null | Variant bought (product reviews only) |
| `images` | string[] | Buyer photos (product reviews only) |
| `verified_purchase` | boolean \| null | Verified purchase (TikTok Shop, Amazon, Walmart and Shopee reviews) |

## When you are charged

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=threads.posts.replies.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/threads/posts/replies/list?url=https%3A%2F%2Fwww.threads.com%2F%40beckylouise66%2Fpost%2FDf2f5lKiFDy" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/threads/posts/replies/list",
    params={"url": "https://www.threads.com/@beckylouise66/post/Df2f5lKiFDy"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/threads/posts/replies/list?url=https%3A%2F%2Fwww.threads.com%2F%40beckylouise66%2Fpost%2FDf2f5lKiFDy", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "threads.posts.replies.list",
  "params": {
    "url": "https://www.threads.com/@beckylouise66/post/Df2f5lKiFDy"
  },
  "max_price": "0.006"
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
        "id": "Df2f5lKiFD2",
        "platform": "threads",
        "text": "First frost on the tent this morning 2",
        "created_at": "2025-11-18T19:06:40.000Z",
        "author": {
          "id": "frost.camper",
          "name": "Frost Camper"
        },
        "likes": 355,
        "reply_count": 12
      },
      {
        "id": "Df2f5lKiFD3",
        "platform": "threads",
        "text": "First frost on the tent this morning 3",
        "created_at": "2025-11-18T18:06:40.000Z",
        "author": {
          "id": "frost.camper",
          "name": "Frost Camper"
        },
        "likes": 355,
        "reply_count": 12
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "threads.posts.replies.list",
    "platform": "threads",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.006",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Threads endpoints

- [Threads post search](https://feedmcp.com/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Threads post](https://feedmcp.com/apis/threads/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Threads profile](https://feedmcp.com/apis/threads/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Threads user posts](https://feedmcp.com/apis/threads/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the Threads post replies endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A post is its link (threads.com/@user/post/code) or just the code; an account is the username (without the @).

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `threads.posts.replies.list`.

## Related answers & guides

- [Is there a unified API for Pinterest pins/boards and Threads public posts?](https://feedmcp.com/answers/pinterest-and-threads-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/threads/posts/replies/list/](https://feedmcp.com/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
