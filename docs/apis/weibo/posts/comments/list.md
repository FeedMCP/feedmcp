---
title: "Weibo post comments API: $0.003 a call | FeedMCP"
description: "Comments under a Weibo post: text, time, commenter and likes, page by page. $0.003 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/weibo/posts/comments/list/"
---
[Data APIs](../../../../apis.md) / [Weibo](../../../weibo.md)


# Weibo post comments API

Comments under a Weibo post: text, time, commenter and likes, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/weibo/posts/comments/list` |
| ID | `weibo.posts.comments.list` |
| Price | **$0.003** / call |
| Returns | A page of Comment objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | yes | Post ID |
| `limit` | integer | no | Items per page, default 20. A page holds at most 20; larger values also return 20 |
| `cursor` | string | no | Pagination cursor. Leave it out for the first page; pass page.next_cursor for the next. Each page is billed on its own |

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

$0.003 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=weibo.posts.comments.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/weibo/posts/comments/list?id=5112345678901234" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/weibo/posts/comments/list",
    params={"id": "5112345678901234"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/weibo/posts/comments/list?id=5112345678901234", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "weibo.posts.comments.list",
  "params": {
    "id": "5112345678901234"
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
    "items": [
      {
        "id": "512000000000001",
        "platform": "weibo",
        "text": "说得对 1",
        "created_at": "2025-11-18T03:00:00.000Z",
        "author": {
          "id": "301",
          "name": "网友1"
        },
        "likes": 5,
        "reply_count": 0
      },
      {
        "id": "512000000000002",
        "platform": "weibo",
        "text": "说得对 2",
        "created_at": "2025-11-18T03:00:00.000Z",
        "author": {
          "id": "302",
          "name": "网友2"
        },
        "likes": 5,
        "reply_count": 0
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "weibo.posts.comments.list",
    "platform": "weibo",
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

## Other Weibo endpoints

- [Weibo trending searches](https://feedmcp.com/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Weibo post](https://feedmcp.com/apis/weibo/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Weibo user profile](https://feedmcp.com/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Weibo user posts](https://feedmcp.com/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Weibo realtime search](https://feedmcp.com/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Weibo comment replies](https://feedmcp.com/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Weibo account search](https://feedmcp.com/apis/weibo/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Weibo post comments endpoint cost?

$0.003 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A post ID is the number or code in a post link; a user ID is the number after /u/.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page, up to 50 a page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `weibo.posts.comments.list`.

## Related answers & guides

- [Guide：Does Weibo Have an API? Python Guide for Real-Time Search, Comments & Hot Search (2026)](https://feedmcp.com/guides/weibo-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can AI read Zhihu Q&As, Zhihu Hot List and Weibo trending posts & comments?](https://feedmcp.com/answers/can-ai-read-zhihu-and-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [MediaCrawler keeps breaking or requiring login—what is a reliable API alternative?](https://feedmcp.com/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/weibo/posts/comments/list/](https://feedmcp.com/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
