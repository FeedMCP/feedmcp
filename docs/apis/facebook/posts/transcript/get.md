---
title: "Facebook video transcript API: $0.006 a call | FeedMCP"
description: "What is said in a Facebook video post or reel, as one text; captions first, AI transcription for videos up to two minutes otherwise. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/facebook/posts/transcript/get/"
---
[Data APIs](../../../../apis.md) / [Facebook](../../../facebook.md)


# Facebook video transcript API

What is said in a Facebook video post or reel, as one text; captions first, AI transcription for videos up to two minutes otherwise.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/facebook/posts/transcript/get` |
| ID | `facebook.posts.transcript.get` |
| Price | **$0.006** / call |
| Returns | One Transcript object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Captions first, then AI transcription for videos up to two minutes; longer ones return `video_too_long`, free of charge. Posts without video and videos without speech return not found, also free.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `url` | string | yes | Link to the video post or reel (facebook.com/reel/… or …/videos/…) |

## Returned fields

`data.item` is one Transcript object, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | The video or post ID, as the platform’s detail endpoint takes it |
| `platform` | string | Platform |
| `url` | string \| null | Video or post link |
| `language` | string \| null | Caption language (when the platform says) |
| `text` | string | The full transcript |
| `segments` | {start, end, text}[] | Timed segments in seconds (YouTube, TikTok, Instagram and Reddit; empty elsewhere) |
| `duration_seconds` | number \| null | Video length in seconds |
| `source` | 'captions' \| 'ai' \| null | captions (the platform’s own), ai (AI transcription) or null (not known) |

## When you are charged

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=facebook.posts.transcript.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/facebook/posts/transcript/get?url=https%3A%2F%2Fwww.facebook.com%2Freel%2F1642896987033119" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/facebook/posts/transcript/get",
    params={"url": "https://www.facebook.com/reel/1642896987033119"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/facebook/posts/transcript/get?url=https%3A%2F%2Fwww.facebook.com%2Freel%2F1642896987033119", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "facebook.posts.transcript.get",
  "params": {
    "url": "https://www.facebook.com/reel/1642896987033119"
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
    "item": {
      "id": "1642896987033119",
      "platform": "facebook",
      "url": "https://www.facebook.com/reel/1642896987033119",
      "language": null,
      "text": "Pack light and start before sunrise.",
      "segments": [],
      "duration_seconds": null,
      "source": null
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "facebook.posts.transcript.get",
    "platform": "facebook",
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

## Other Facebook endpoints

- [Facebook page](https://feedmcp.com/apis/facebook/pages/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Facebook page posts](https://feedmcp.com/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Facebook post](https://feedmcp.com/apis/facebook/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Facebook post comments](https://feedmcp.com/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Facebook Marketplace search](https://feedmcp.com/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Facebook Marketplace listing](https://feedmcp.com/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Facebook video transcript endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A public page is the name or number after facebook.com/, or the page link; a post takes its link.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `facebook.posts.transcript.get`.

---

HTML version: https://feedmcp.com/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/facebook/posts/transcript/get/](https://feedmcp.com/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
