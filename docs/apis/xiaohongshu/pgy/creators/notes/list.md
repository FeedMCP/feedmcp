---
title: "PGY blogger notes API: $0.06 a call | FeedMCP"
description: "Eight of a blogger’s notes (newest, most read or most engaged) with PGY’s impressions, reads, engagements and saves, plus the brand behind sponsored ones. $0.06 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/xiaohongshu/pgy/creators/notes/list/"
---
[Data APIs](../../../../../apis.md) / [Xiaohongshu (RedNote)](../../../../xiaohongshu.md)


# PGY blogger notes API

Eight of a blogger’s notes (newest, most read or most engaged) with PGY’s impressions, reads, engagements and saves, plus the brand behind sponsored ones.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/xiaohongshu/pgy/creators/notes/list` |
| ID | `xiaohongshu.pgy.creators.notes.list` |
| Price | **$0.06** / call |
| Returns | A page of Post objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Eight notes, no further pages for now (the upstream paging does not work); use `sort` for the newest, most read or most engaged eight. `tags` holds the sponsoring brand.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | yes | The blogger’s Xiaohongshu user ID (after /profile/ in the link), or the link itself |
| `sort` | `latest` / `reads` / `engagement` | no | latest, reads (most read) or engagement (most engaged); default `latest` |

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

$0.06 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=xiaohongshu.pgy.creators.notes.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/xiaohongshu/pgy/creators/notes/list?id=612722f1000000000101d7ec" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/xiaohongshu/pgy/creators/notes/list",
    params={"id": "612722f1000000000101d7ec"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/xiaohongshu/pgy/creators/notes/list?id=612722f1000000000101d7ec", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "xiaohongshu.pgy.creators.notes.list",
  "params": {
    "id": "612722f1000000000101d7ec"
  },
  "max_price": "0.06"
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
        "id": "6afe7460000000001802571a",
        "platform": "xiaohongshu",
        "type": "video",
        "url": "https://www.xiaohongshu.com/explore/6afe7460000000001802571a",
        "title": "早冬的雪 1",
        "text": null,
        "created_at": "2026-11-19T09:59:14.000Z",
        "author": {
          "id": "612722f1000000000101d7ec",
          "name": "山野博主"
        },
        "metrics": {
          "impressions": 11422,
          "views": 880,
          "likes": null,
          "comments": null,
          "shares": null,
          "favorites": 7,
          "engagements": 66
        },
        "cover": null,
        "duration_seconds": null,
        "tags": [
          "某户外品牌"
        ]
      },
      {
        "id": "6afe7460000000001802572a",
        "platform": "xiaohongshu",
        "type": "video",
        "url": "https://www.xiaohongshu.com/explore/6afe7460000000001802572a",
        "title": "早冬的雪 2",
        "text": null,
        "created_at": "2026-11-19T09:59:14.000Z",
        "author": {
          "id": "612722f1000000000101d7ec",
          "name": "山野博主"
        },
        "metrics": {
          "impressions": 11422,
          "views": 880,
          "likes": null,
          "comments": null,
          "shares": null,
          "favorites": 7,
          "engagements": 66
        },
        "cover": null,
        "duration_seconds": null,
        "tags": [
          "某户外品牌"
        ]
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "xiaohongshu.pgy.creators.notes.list",
    "platform": "xiaohongshu",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.06",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Xiaohongshu (RedNote) endpoints

- [Xiaohongshu note](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03 ($0.07 / $0.10 on automatic fallback)
- [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03 ($0.07 / $0.10 on automatic fallback)
- [Xiaohongshu creator profile](https://feedmcp.com/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [Xiaohongshu creator notes](https://feedmcp.com/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [Xiaohongshu note search](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.04 ($0.05 / $0.07 / $0.09 / $0.10 / $0.12 on automatic fallback)
- [Xiaohongshu comment replies](https://feedmcp.com/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [Xiaohongshu account search](https://feedmcp.com/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [PGY blogger search](https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger profile](https://feedmcp.com/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger overview](https://feedmcp.com/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger note performance](https://feedmcp.com/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger daily figures](https://feedmcp.com/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger follower profile](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger follower quality](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger follower history](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY similar bloggers](https://feedmcp.com/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY note figures](https://feedmcp.com/apis/xiaohongshu/pgy/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY trending notes](https://feedmcp.com/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY keyword overview](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY keyword daily index](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY related keywords](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [Xiaohongshu shop product search](https://feedmcp.com/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [Xiaohongshu shop product](https://feedmcp.com/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [Xiaohongshu product reviews](https://feedmcp.com/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0086

## Questions

### How much does the PGY blogger notes endpoint cost?

$0.06 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A note ID is the part after /explore/ in a note link; a share link (xhslink.com) works too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `xiaohongshu.pgy.creators.notes.list`.

## Related answers & guides

- [Guide：Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Xiaohongshu (RedNote) API in Python (2026): No Cookies](https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/xiaohongshu/pgy/creators/notes/list/](https://feedmcp.com/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
