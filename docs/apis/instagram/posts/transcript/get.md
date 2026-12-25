---
title: "Instagram transcript API: $0.006 a call | FeedMCP"
description: "What is said in an Instagram reel or video post: full text and timed segments; AI transcription, videos up to two minutes. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/instagram/posts/transcript/get/"
---
[Data APIs](../../../../apis.md) / [Instagram](../../../instagram.md)


# Instagram transcript API

What is said in an Instagram reel or video post: full text and timed segments; AI transcription, videos up to two minutes.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/instagram/posts/transcript/get` |
| ID | `instagram.posts.transcript.get` |
| Price | **$0.006** / call |
| Returns | One Transcript object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> AI transcription for videos up to two minutes; longer ones return `video_too_long`, free of charge. A video without speech returns not found, also free.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Shortcode (after /reel/ or /p/) |
| `url` | string | <span class="nw">one of</span> | Video or post link |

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

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=instagram.posts.transcript.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/instagram/posts/transcript/get?id=DPGqRCPjdGs" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/instagram/posts/transcript/get",
    params={"id": "DPGqRCPjdGs"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/instagram/posts/transcript/get?id=DPGqRCPjdGs", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "instagram.posts.transcript.get",
  "params": {
    "id": "DPGqRCPjdGs"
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
      "id": "DPGqRCPjdGs",
      "platform": "instagram",
      "url": "https://www.instagram.com/reel/DPGqRCPjdGs/",
      "language": null,
      "text": "I like the color.",
      "segments": [
        {
          "start": 0.38,
          "end": 1.48,
          "text": "I like the color."
        }
      ],
      "duration_seconds": 8.7,
      "source": "ai"
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "instagram.posts.transcript.get",
    "platform": "instagram",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "78a30834bab340f8",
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

## Other Instagram endpoints

- [Instagram profile](https://feedmcp.com/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Instagram account posts](https://feedmcp.com/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Instagram post](https://feedmcp.com/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Instagram post comments](https://feedmcp.com/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Instagram hashtag posts](https://feedmcp.com/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Instagram reels search](https://feedmcp.com/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Instagram comment replies](https://feedmcp.com/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Instagram account search](https://feedmcp.com/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Step-by-step use cases

- [Instagram Reels Search API](https://feedmcp.com/instagram-reels-search-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

## Questions

### How much does the Instagram transcript endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A post is the shortcode after /p/ or /reel/, or the link itself; accounts take the username (without the @).

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `instagram.posts.transcript.get`.

## Related answers & guides

- [Guide：Instagram Reels & TikTok Shop API in Python (2026): AI Transcripts, Hashtags & Verified Buyer Reviews](https://feedmcp.com/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can AI read Instagram posts, Reels and comments without logging in?](https://feedmcp.com/answers/can-ai-read-instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can I export posts and comments from a public Instagram account?](https://feedmcp.com/answers/export-instagram-posts-and-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/instagram/posts/transcript/get/](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
