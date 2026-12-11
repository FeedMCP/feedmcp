---
title: "Zhihu question API: $0.002 a call | FeedMCP"
description: "One question: title, description, topics, answers, followers, views and comments. $0.002 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/zhihu/questions/get/"
---
[Data APIs](../../../apis.md) / [Zhihu](../../zhihu.md)


# Zhihu question API

One question: title, description, topics, answers, followers, views and comments.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/zhihu/questions/get` |
| ID | `zhihu.questions.get` |
| Price | **$0.002** / call |
| Returns | One Post object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Question ID (the number after /question/) |
| `url` | string | <span class="nw">one of</span> | Question link |

Use `view=full` to add reviewed platform business fields as `raw`, at the same price.

## Returned fields

`data.item` is one Post object, with the same fields on every platform:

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

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=zhihu.questions.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/zhihu/questions/get?id=2106822157141534109" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/zhihu/questions/get",
    params={"id": "2106822157141534109"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/zhihu/questions/get?id=2106822157141534109", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "zhihu.questions.get",
  "params": {
    "id": "2106822157141534109"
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
    "item": {
      "id": "2106822157141534109",
      "platform": "zhihu",
      "type": "question",
      "url": "https://www.zhihu.com/question/2106822157141534109",
      "title": "第一次露营应该准备什么？",
      "text": "周末想带家人去露营",
      "created_at": "2025-11-18T21:06:40.000Z",
      "author": null,
      "metrics": {
        "views": 6309564,
        "comments": 8,
        "answers": 1175,
        "followers": 2847
      },
      "cover": null,
      "tags": [
        "露营",
        "户外运动"
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "zhihu.questions.get",
    "platform": "zhihu",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "207c855a0b600595",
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

## Other Zhihu endpoints

- [Zhihu search](https://feedmcp.com/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002
- [Zhihu hot list](https://feedmcp.com/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002
- [Zhihu question answers](https://feedmcp.com/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002
- [Zhihu answer](https://feedmcp.com/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002
- [Zhihu answer comments](https://feedmcp.com/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002
- [Zhihu profile](https://feedmcp.com/apis/zhihu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002
- [Zhihu user answers](https://feedmcp.com/apis/zhihu/users/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002
- [Zhihu comment replies](https://feedmcp.com/apis/zhihu/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002
- [Zhihu account search](https://feedmcp.com/apis/zhihu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.002

## Questions

### How much does the Zhihu question endpoint cost?

$0.002 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A question ID is the number after /question/, an answer ID the number after /answer/; a user is the token after /people/.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `zhihu.questions.get`.

## Related answers & guides

- [Guide：Does Zhihu Have an API? Python Guide to Search Q&As, Read Full Answers & Comments (2026)](https://feedmcp.com/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can AI read Zhihu Q&As, Zhihu Hot List and Weibo trending posts & comments?](https://feedmcp.com/answers/can-ai-read-zhihu-and-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export top answers and comments for a Zhihu question?](https://feedmcp.com/answers/export-zhihu-answers-and-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [MediaCrawler keeps breaking or requiring login—what is a reliable API alternative?](https://feedmcp.com/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/zhihu/questions/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/zhihu/questions/get/](https://feedmcp.com/apis/zhihu/questions/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
