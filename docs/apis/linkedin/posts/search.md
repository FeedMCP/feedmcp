---
title: "LinkedIn post search API: $0.006 a call | FeedMCP"
description: "Find public posts by keyword, with author, time, likes and comments; results come from a search engine index of LinkedIn. $0.006 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/linkedin/posts/search/"
---
[Data APIs](../../../apis.md) / [LinkedIn](../../linkedin.md)


# LinkedIn post search API

Find public posts by keyword, with author, time, likes and comments; results come from a search engine index of LinkedIn.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/linkedin/posts/search` |
| ID | `linkedin.posts.search` |
| Price | **$0.006** / call |
| Returns | A page of Post objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Results come from a search engine index of public LinkedIn pages, not LinkedIn search, so they are not complete. 10 a page, up to page 11.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
| `time` | `any` / `hour` / `day` / `week` / `month` / `year` | no | Posted within: any, hour, day, week, month or year; default `any` |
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

$0.006 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=linkedin.posts.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/linkedin/posts/search?keyword=camping" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/linkedin/posts/search",
    params={"keyword": "camping"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/linkedin/posts/search?keyword=camping", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "linkedin.posts.search",
  "params": {
    "keyword": "camping"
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
    "items": [
      {
        "id": "7528369866056269821",
        "platform": "linkedin",
        "type": "post",
        "url": "https://www.linkedin.com/posts/jane-trail_outdoor-activity-7528369866056269821-abcd",
        "title": null,
        "text": "What we learned shipping 10,000 tents this season #outdoorgear 1",
        "created_at": "2026-11-17T08:14:06.415Z",
        "author": {
          "id": "jane-trail",
          "name": "Jane Trail",
          "avatar": "https://media.licdn.com/a.jpg"
        },
        "metrics": {
          "likes": 41,
          "comments": 6
        },
        "cover": null,
        "tags": [
          "outdoorgear"
        ]
      },
      {
        "id": "7528369866056269822",
        "platform": "linkedin",
        "type": "post",
        "url": "https://www.linkedin.com/posts/jane-trail_outdoor-activity-7528369866056269822-abcd",
        "title": null,
        "text": "What we learned shipping 10,000 tents this season #outdoorgear 2",
        "created_at": "2026-11-17T08:14:06.415Z",
        "author": {
          "id": "jane-trail",
          "name": "Jane Trail",
          "avatar": "https://media.licdn.com/a.jpg"
        },
        "metrics": {
          "likes": 41,
          "comments": 6
        },
        "cover": null,
        "tags": [
          "outdoorgear"
        ]
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "linkedin.posts.search",
    "platform": "linkedin",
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

## Other LinkedIn endpoints

- [LinkedIn post](https://feedmcp.com/apis/linkedin/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [LinkedIn profile](https://feedmcp.com/apis/linkedin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [LinkedIn company](https://feedmcp.com/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [LinkedIn company posts](https://feedmcp.com/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [LinkedIn ad search](https://feedmcp.com/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [LinkedIn ad](https://feedmcp.com/apis/linkedin/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [LinkedIn video transcript](https://feedmcp.com/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the LinkedIn post search endpoint cost?

$0.006 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A person is the part after /in/, a company the part after /company/; a post is its link or its activity number.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `linkedin.posts.search`.

## Related answers & guides

- [Guide：LinkedIn Public Data & Ad Library API in Python (2026): No Login, No Cookies, Commercial-Safe](https://feedmcp.com/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API?](https://feedmcp.com/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/linkedin/posts/search/](https://feedmcp.com/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
