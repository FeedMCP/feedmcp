---
title: "YouTube comment replies API: $0.003 a call | FeedMCP"
description: "Replies under one YouTube comment: text, time, author and likes, page by page. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/youtube/videos/comments/replies/list/"
---
[Data APIs](../../../../../apis.md) / [YouTube](../../../../youtube.md)


# YouTube comment replies API

Replies under one YouTube comment: text, time, author and likes, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/youtube/videos/comments/replies/list` |
| ID | `youtube.videos.comments.replies.list` |
| Price | **$0.003** / call |
| Returns | A page of Comment objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> YouTube replies are fetched with the comment’s `replies_token` from the comment list, not its ID.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `token` | string | yes | replies_token of the comment, from the comment list |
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

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=youtube.videos.comments.replies.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/youtube/videos/comments/replies/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/youtube/videos/comments/replies/list",
    params={},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/youtube/videos/comments/replies/list", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "youtube.videos.comments.replies.list",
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
        "id": "Ugyv6rkt-mock1",
        "platform": "youtube",
        "text": "Spend on the sleeping bag first 1",
        "created_at": "2027-01-01T03:39:53.833Z",
        "author": {
          "id": "UCmockViewer1",
          "name": "@viewer1"
        },
        "likes": 4,
        "reply_count": 0,
        "replies_token": null
      },
      {
        "id": "Ugyv6rkt-mock2",
        "platform": "youtube",
        "text": "Spend on the sleeping bag first 2",
        "created_at": "2027-01-01T03:39:53.833Z",
        "author": {
          "id": "UCmockViewer2",
          "name": "@viewer2"
        },
        "likes": 4,
        "reply_count": 0,
        "replies_token": null
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "youtube.videos.comments.replies.list",
    "platform": "youtube",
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

## Other YouTube endpoints

- [YouTube video search](https://feedmcp.com/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [YouTube video](https://feedmcp.com/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [YouTube video comments](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [YouTube channel](https://feedmcp.com/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [YouTube channel videos](https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [YouTube channel search](https://feedmcp.com/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [YouTube transcript](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Step-by-step use cases

- [YouTube Comments API: Comments and Nested Replies](https://feedmcp.com/youtube-comments-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

## Questions

### How much does the YouTube comment replies endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A video ID is the 11 characters after v= in a link; a channel is the channel ID starting with UC (author.id in video and search results); @handles are not supported yet.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `youtube.videos.comments.replies.list`.

## Related answers & guides

- [Guide：YouTube Data API in Python (2026): Bypass the 100-Search Quota Wall, Pull Transcripts & Nested Replies](https://feedmcp.com/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can AI fetch YouTube video transcripts, comments and channel videos?](https://feedmcp.com/answers/can-ai-read-youtube-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I batch export transcripts and comments for a YouTube channel?](https://feedmcp.com/answers/export-youtube-comments-and-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/youtube/videos/comments/replies/list/](https://feedmcp.com/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
