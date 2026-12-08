---
title: "Pinterest search API: $0.004 a call | FeedMCP"
description: "Search pins by keyword: title, description, image and pinner, page by page. $0.004 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/pinterest/pins/search/"
---
[Data APIs](../../../apis.md) / [Pinterest](../../pinterest.md)


# Pinterest search API

Search pins by keyword: title, description, image and pinner, page by page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/pinterest/pins/search` |
| ID | `pinterest.pins.search` |
| Price | **$0.004** / call |
| Returns | A page of Post objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Search results carry no save or repin counts; pass the pin ID to the pin endpoint for those. For pins without a description, `text` is the image description Pinterest generates.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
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

$0.004 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=pinterest.pins.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/pinterest/pins/search?keyword=camping" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/pinterest/pins/search",
    params={"keyword": "camping"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/pinterest/pins/search?keyword=camping", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "pinterest.pins.search",
  "params": {
    "keyword": "camping"
  },
  "max_price": "0.004"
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
        "id": "899664463194034391",
        "platform": "pinterest",
        "type": "post",
        "url": "https://www.pinterest.com/pin/899664463194034391/",
        "title": "Lakeside camp setup 1",
        "text": "a tent next to a lake at sunset",
        "created_at": "2026-10-29T16:09:24.000Z",
        "author": {
          "id": "lake.camper",
          "name": "Lake Camper"
        },
        "metrics": {
          "likes": 14,
          "comments": null,
          "shares": null,
          "favorites": 80,
          "repins": 79
        },
        "cover": "https://i.pinimg.com/originals/aa/bb/cc.jpg",
        "link": null
      },
      {
        "id": "899664463194034392",
        "platform": "pinterest",
        "type": "post",
        "url": "https://www.pinterest.com/pin/899664463194034392/",
        "title": "Lakeside camp setup 2",
        "text": "a tent next to a lake at sunset",
        "created_at": "2026-10-29T16:09:24.000Z",
        "author": {
          "id": "lake.camper",
          "name": "Lake Camper"
        },
        "metrics": {
          "likes": 14,
          "comments": null,
          "shares": null,
          "favorites": 80,
          "repins": 79
        },
        "cover": "https://i.pinimg.com/originals/aa/bb/cc.jpg",
        "link": null
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "pinterest.pins.search",
    "platform": "pinterest",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "3ead3b299b6e8fb7",
    "billing": {
      "charged": true,
      "amount": "0.004",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Pinterest endpoints

- [Pinterest pin](https://feedmcp.com/apis/pinterest/pins/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.004
- [Pinterest board pins](https://feedmcp.com/apis/pinterest/boards/pins/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.004

## Questions

### How much does the Pinterest search endpoint cost?

$0.004 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A pin is the number after /pin/, or the link itself; a board takes its link (pinterest.com/user/board/).

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `pinterest.pins.search`.

## Related answers & guides

- [Is there a unified API for Pinterest pins/boards and Threads public posts?](https://feedmcp.com/answers/pinterest-and-threads-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/pinterest/pins/search/](https://feedmcp.com/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
