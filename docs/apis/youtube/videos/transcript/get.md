---
title: "YouTube transcript API: $0.006 a call | FeedMCP"
description: "The full transcript of a YouTube video with timed segments, in a language of your choice; uses YouTube captions, any length. $0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/youtube/videos/transcript/get/"
---
[Data APIs](../../../../apis.md) / [YouTube](../../../youtube.md)


# YouTube transcript API

The full transcript of a YouTube video with timed segments, in a language of your choice; uses YouTube captions, any length.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/youtube/videos/transcript/get` |
| ID | `youtube.videos.transcript.get` |
| Price | **$0.006** / call |
| Returns | One Transcript object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Uses YouTube captions, auto-generated included, any length; `language` picks the track, falling back to the default one.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Video ID (the 11 characters after v=) |
| `url` | string | <span class="nw">one of</span> | Video or post link |
| `language` | string | no | Caption language, a two-letter code such as en, zh or ja; the default track if left out |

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

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=youtube.videos.transcript.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/youtube/videos/transcript/get?id=Hz033eUq6Qw" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/youtube/videos/transcript/get",
    params={"id": "Hz033eUq6Qw"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/youtube/videos/transcript/get?id=Hz033eUq6Qw", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "youtube.videos.transcript.get",
  "params": {
    "id": "Hz033eUq6Qw"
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
      "id": "Hz033eUq6Qw",
      "platform": "youtube",
      "url": "https://www.youtube.com/watch?v=Hz033eUq6Qw",
      "language": "English",
      "text": "Need some help? It is getting windy now.",
      "segments": [
        {
          "start": 97.4,
          "end": 101.58,
          "text": "Need some help?"
        },
        {
          "start": 101.6,
          "end": 104,
          "text": "It is getting windy now."
        }
      ],
      "duration_seconds": null,
      "source": "captions"
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "youtube.videos.transcript.get",
    "platform": "youtube",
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

## Other YouTube endpoints

- [YouTube video search](https://feedmcp.com/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [YouTube video](https://feedmcp.com/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [YouTube video comments](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [YouTube channel](https://feedmcp.com/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [YouTube channel videos](https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [YouTube comment replies](https://feedmcp.com/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [YouTube channel search](https://feedmcp.com/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Step-by-step use cases

- [YouTube Transcript API](https://feedmcp.com/youtube-transcript-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

## Questions

### How much does the YouTube transcript endpoint cost?

$0.006 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A video ID is the 11 characters after v= in a link; a channel is the channel ID starting with UC (author.id in video and search results); @handles are not supported yet.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `youtube.videos.transcript.get`.

## Related answers & guides

- [Guide：YouTube Data API in Python (2026): Bypass the 100-Search Quota Wall, Pull Transcripts & Nested Replies](https://feedmcp.com/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can AI fetch YouTube video transcripts, comments and channel videos?](https://feedmcp.com/answers/can-ai-read-youtube-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I batch export transcripts and comments for a YouTube channel?](https://feedmcp.com/answers/export-youtube-comments-and-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/youtube/videos/transcript/get/](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
