---
title: "YouTube channel videos API: $0.003 a call | FeedMCP"
description: "A channel's videos, newest first, with view counts, page by page. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/youtube/channels/videos/list/"
---
[Data APIs](../../../../apis.md) / [YouTube](../../../youtube.md)


# YouTube channel videos API

A channel's videos, newest first, with view counts, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/youtube/channels/videos/list` |
| ID | `youtube.channels.videos.list` |
| Price | **$0.003** / call |
| Returns | A page of Post objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> The list carries views only, with no likes, comments or descriptions; times are approximate.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | yes | Channel ID (starts with UC) |
| `cursor` | string | no | Pagination cursor. Leave it out for the first page; pass page.next_cursor for the next. Each page is billed on its own |

## Returned fields

`data.items` is a list of Post objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | The platform ID, which the platform's detail endpoint takes: TikTok or Douyin video ID, YouTube video ID, Instagram or Threads code, X post ID, Telegram "channel/number", Reddit short ID, LinkedIn activity number, Pinterest pin number, Kuaishou 3x… video ID, WeChat Channels object ID, Zhihu answer, question or article ID, Xiaohongshu note ID, BV ID, Weibo ID or article ID |
| `platform` | string | Platform: tiktok, youtube, instagram, x, threads, telegram, reddit, linkedin, facebook, pinterest, xiaohongshu, douyin, kuaishou, wechat_mp, wechat_channels, weibo, zhihu or bilibili |
| `type` | string | video, note, article, post (Weibo, X, Threads, Telegram, Reddit, LinkedIn, Facebook, Pinterest, Instagram photos), question or answer (Zhihu) |
| `url` | string | Link to the original |
| `title` | string \| null | Title (YouTube, Reddit, Pinterest, Bilibili, Xiaohongshu and WeChat; for a Zhihu answer, its question; null elsewhere) |
| `text` | string \| null | Body text or caption |
| `created_at` | string \| null | Published at, ISO 8601, UTC |
| `author.id` | string \| null | Author ID; pass it straight to that platform's account endpoints |
| `author.name` | string \| null | Author name |
| `metrics.views` | number \| null | Views or plays (null when the platform hides it) |
| `metrics.likes` | number \| null | Likes (score on Reddit, total reactions on Facebook) |
| `metrics.comments` | number \| null | Comments |
| `metrics.shares` | number \| null | Shares or reposts (reposts on X) |
| `metrics.quotes` | number \| null | Quotes (X and Threads) |
| `metrics.reactions` | number \| null | Total reactions (Telegram only) |
| `metrics.answers` | number \| null | Answers (Zhihu questions only) |
| `metrics.upvote_ratio` | number \| null | Upvote ratio from 0 to 1 (Reddit only) |
| `metrics.repins` | number \| null | Repins (Pinterest only) |
| `metrics.favorites` | number \| null | Saves (bookmarks on X, saves on Pinterest) |
| `cover` | string \| null | Cover image URL |
| `duration_seconds` | number \| null | Video length in seconds |
| `tags` | string[] | Hashtags (the flair on Reddit) |
| `community` | string \| null | Subreddit (Reddit only) |
| `link` | string \| null | The page a pin links to (Pinterest only) |

## When you are charged

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=youtube.channels.videos.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/youtube/channels/videos/list?id=UCX6OQ3DkcsbYNE6H8uQQuVA" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/youtube/channels/videos/list",
    params={"id": "UCX6OQ3DkcsbYNE6H8uQQuVA"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/youtube/channels/videos/list?id=UCX6OQ3DkcsbYNE6H8uQQuVA", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "youtube.channels.videos.list",
  "params": {
    "id": "UCX6OQ3DkcsbYNE6H8uQQuVA"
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
        "id": "x0nzap53Nn1",
        "platform": "youtube",
        "type": "video",
        "url": "https://www.youtube.com/watch?v=x0nzap53Nn1",
        "title": "Watch this before you buy camping gear 1",
        "text": "What I would buy again, and what I would skip.",
        "created_at": "2026-12-23T12:48:08.638Z",
        "author": {
          "id": "UCmockChannel0000000000",
          "name": "Trail Notes",
          "avatar": "https://yt3.googleusercontent.com/mock"
        },
        "metrics": {
          "views": 85000,
          "likes": null,
          "comments": null
        },
        "cover": "https://i.ytimg.com/vi/mock/hq720.jpg",
        "duration_seconds": 1157
      },
      {
        "id": "x0nzap53Nn2",
        "platform": "youtube",
        "type": "video",
        "url": "https://www.youtube.com/watch?v=x0nzap53Nn2",
        "title": "Watch this before you buy camping gear 2",
        "text": "What I would buy again, and what I would skip.",
        "created_at": "2026-12-23T12:48:08.638Z",
        "author": {
          "id": "UCmockChannel0000000000",
          "name": "Trail Notes",
          "avatar": "https://yt3.googleusercontent.com/mock"
        },
        "metrics": {
          "views": 85000,
          "likes": null,
          "comments": null
        },
        "cover": "https://i.ytimg.com/vi/mock/hq720.jpg",
        "duration_seconds": 1157
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "youtube.channels.videos.list",
    "platform": "youtube",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "78a30834bab340f8",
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
- [YouTube comment replies](https://feedmcp.com/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [YouTube channel search](https://feedmcp.com/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [YouTube transcript](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Step-by-step use cases

- [YouTube Transcript API](https://feedmcp.com/youtube-transcript-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

## Questions

### How much does the YouTube channel videos endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A video ID is the 11 characters after v= in a link; a channel is the channel ID starting with UC (author.id in video and search results); @handles are not supported yet.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `youtube.channels.videos.list`.

## Related answers & guides

- [Guide：YouTube Data API in Python (2026): Bypass the 100-Search Quota Wall, Pull Transcripts & Nested Replies](https://feedmcp.com/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can AI fetch YouTube video transcripts, comments and channel videos?](https://feedmcp.com/answers/can-ai-read-youtube-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I batch export transcripts and comments for a YouTube channel?](https://feedmcp.com/answers/export-youtube-comments-and-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/youtube/channels/videos/list/](https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
