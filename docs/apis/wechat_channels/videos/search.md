---
title: "WeChat Channels video search API: from $0.03 a call | FeedMCP"
description: "Search WeChat Channels videos through WeChat Search: caption, author, time, length and cover, by latest or hottest, time posted and length, page by page. $0.03 ($0.11 on automatic fallback). Automatic routing respects your balance and key cap. Trial accounts may use a higher tier first. Set X-Max-Price or max_price to 0.03 for base rates only. Failures are free. Successful empty searches are billed."
canonical: "https://feedmcp.com/apis/wechat_channels/videos/search/"
---
[Data APIs](../../../apis.md) / [WeChat Channels](../../wechat_channels.md)


# WeChat Channels video search API

Search WeChat Channels videos through WeChat Search: caption, author, time, length and cover, by latest or hottest, time posted and length, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/wechat_channels/videos/search` |
| ID | `wechat_channels.videos.search` |
| Price | **$0.03 ($0.11 on automatic fallback)** |
| Returns | A page of Post objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `id` is the Channels export_id; pass it straight to the video and comments endpoints. Search results carry no author ID; the video endpoint returns it.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
| `sort` | `relevance` / `latest` / `hot` | no | relevance, latest or hot; default `relevance` |
| `time` | `any` / `day` / `week` / `half_year` | no | Published within: any, day, week or half_year; default `any` |
| `duration` | `all` / `short` / `medium` / `long` | no | Length: all, short (under 5 min), medium (5–10 min) or long (20 min+); default `all` |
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

$0.03 ($0.11 on automatic fallback). Automatic routing respects your balance and key cap. Trial accounts may use a higher tier first. Set X-Max-Price or max_price to 0.03 for base rates only. Failures are free. Successful empty searches are billed.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=wechat_channels.videos.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/wechat_channels/videos/search?keyword=%E9%9C%B2%E8%90%A5" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/wechat_channels/videos/search",
    params={"keyword": "露营"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/wechat_channels/videos/search?keyword=%E9%9C%B2%E8%90%A5", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "wechat_channels.videos.search",
  "params": {
    "keyword": "露营"
  },
  "max_price": "0.11"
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
        "id": "export/UzFfBgAAmock1",
        "platform": "wechat_channels",
        "type": "video",
        "url": null,
        "title": null,
        "text": "雪地露营 1",
        "created_at": "2025-11-17T21:06:40.000Z",
        "author": {
          "id": null,
          "name": "户外补给仓"
        },
        "metrics": {
          "likes": null
        },
        "cover": "https://findermp.video.qq.com/a.jpg",
        "duration_seconds": 78
      },
      {
        "id": "export/UzFfBgAAmock2",
        "platform": "wechat_channels",
        "type": "video",
        "url": null,
        "title": null,
        "text": "雪地露营 2",
        "created_at": "2025-11-16T21:06:40.000Z",
        "author": {
          "id": null,
          "name": "户外补给仓"
        },
        "metrics": {
          "likes": null
        },
        "cover": "https://findermp.video.qq.com/a.jpg",
        "duration_seconds": 78
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "wechat_channels.videos.search",
    "platform": "wechat_channels",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "78a30834bab340f8",
    "billing": {
      "charged": true,
      "amount": "0.03",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other WeChat Channels endpoints

- [WeChat Channels profile](https://feedmcp.com/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [WeChat Channels account videos](https://feedmcp.com/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [WeChat Channels video](https://feedmcp.com/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [WeChat Channels video comments](https://feedmcp.com/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [WeChat Channels comment replies](https://feedmcp.com/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [WeChat Channels live replays](https://feedmcp.com/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.09

## Questions

### How much does the WeChat Channels video search endpoint cost?

$0.03 ($0.11 on automatic fallback). Automatic routing respects your balance and key cap. Trial accounts may use a higher tier first. Set X-Max-Price or max_price to 0.03 for base rates only. Failures are free. Successful empty searches are billed.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

An account is the v2_…@finder ID; a video is the numeric object ID (id in an account's video list) or the id in video search results (export/…).

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `wechat_channels.videos.search`.

## Related answers & guides

- [Guide：WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays](https://feedmcp.com/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Is there an API or MCP server to read WeChat Channels videos, comments and live replays?](https://feedmcp.com/answers/can-ai-read-wechat-channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/wechat_channels/videos/search/](https://feedmcp.com/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
