---
title: "Telegram channel messages API: $0.002 a call | FeedMCP"
description: "A public channel's messages, newest first, with views and reactions, page by page. $0.002 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/telegram/channels/posts/list/"
---
[Data APIs](../../../../apis.md) / [Telegram](../../../telegram.md)


# Telegram channel messages API

A public channel's messages, newest first, with views and reactions, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/telegram/channels/posts/list` |
| ID | `telegram.channels.posts.list` |
| Price | **$0.002** / call |
| Returns | A page of Post objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Views are the rounded figures Telegram shows (such as 342K); `metrics.reactions` is the total of all reactions.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | yes | Channel username |
| `limit` | integer | no | Items per page, default 20, at most 50 |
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

$0.002 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=telegram.channels.posts.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/telegram/channels/posts/list?id=durov" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/telegram/channels/posts/list",
    params={"id": "durov"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/telegram/channels/posts/list?id=durov", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "telegram.channels.posts.list",
  "params": {
    "id": "durov"
  },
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
        "id": "campnews/569",
        "platform": "telegram",
        "type": "post",
        "url": "https://t.me/campnews/569",
        "title": null,
        "text": "Weekend weather outlook for the national parks 1",
        "created_at": "2026-11-19T22:12:20.000Z",
        "author": {
          "id": "campnews",
          "name": "Camp News"
        },
        "metrics": {
          "views": 34200,
          "reactions": 1200
        },
        "cover": null
      },
      {
        "id": "campnews/568",
        "platform": "telegram",
        "type": "post",
        "url": "https://t.me/campnews/568",
        "title": null,
        "text": "Weekend weather outlook for the national parks 2",
        "created_at": "2026-11-19T22:12:20.000Z",
        "author": {
          "id": "campnews",
          "name": "Camp News"
        },
        "metrics": {
          "views": 34200,
          "reactions": 1200
        },
        "cover": null
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "telegram.channels.posts.list",
    "platform": "telegram",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0afc70419fa17b4",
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

## Other Telegram endpoints

- [Telegram channel](https://feedmcp.com/apis/telegram/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002
- [Telegram message](https://feedmcp.com/apis/telegram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002

## Questions

### How much does the Telegram channel messages endpoint cost?

$0.002 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

Public channels only: a channel is the name after t.me/, a message is the number after t.me/channel/.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page, up to 50 a page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `telegram.channels.posts.list`.

## Related answers & guides

- [How can I monitor public Telegram channels via REST API without MTProto?](https://feedmcp.com/answers/telegram-public-channel-monitoring-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/telegram/channels/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/telegram/channels/posts/list/](https://feedmcp.com/apis/telegram/channels/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
