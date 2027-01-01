---
title: "X post replies API: $0.003 a call | FeedMCP"
description: "Replies under a post: text, time, author, likes and reply count. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/x/posts/replies/list/"
---
[Data APIs](../../../../apis.md) / [X (Twitter)](../../../x.md)


# X post replies API

Replies under a post: text, time, author, likes and reply count.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/x/posts/replies/list` |
| ID | `x.posts.replies.list` |
| Price | **$0.003** / call |
| Returns | A page of Comment objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Returns the first batch of replies (usually 10–40); further pages are not available yet.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | yes | Post ID |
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

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=x.posts.replies.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/x/posts/replies/list?id=2123520987698270687" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/x/posts/replies/list",
    params={"id": "2123520987698270687"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/x/posts/replies/list?id=2123520987698270687", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "x.posts.replies.list",
  "params": {
    "id": "2123520987698270687"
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
        "id": "212353636803512771",
        "platform": "x",
        "text": "Looks cold out there 1",
        "created_at": "2026-11-19T21:58:18.000Z",
        "author": {
          "id": "reader1",
          "name": "Reader 1"
        },
        "likes": 3,
        "reply_count": 1
      },
      {
        "id": "212353636803512772",
        "platform": "x",
        "text": "Looks cold out there 2",
        "created_at": "2026-11-19T21:58:18.000Z",
        "author": {
          "id": "reader2",
          "name": "Reader 2"
        },
        "likes": 3,
        "reply_count": 1
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "x.posts.replies.list",
    "platform": "x",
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

## Other X (Twitter) endpoints

- [X post search](https://feedmcp.com/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [X post](https://feedmcp.com/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X profile](https://feedmcp.com/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X account posts](https://feedmcp.com/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X trends](https://feedmcp.com/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [X user followers](https://feedmcp.com/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X user following](https://feedmcp.com/apis/x/users/following/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X post retweeters](https://feedmcp.com/apis/x/posts/retweeters/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X community](https://feedmcp.com/apis/x/communities/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X community members](https://feedmcp.com/apis/x/communities/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X community posts](https://feedmcp.com/apis/x/communities/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X list posts](https://feedmcp.com/apis/x/lists/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X list members](https://feedmcp.com/apis/x/lists/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X list followers](https://feedmcp.com/apis/x/lists/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X post quotes](https://feedmcp.com/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0005 per item ($0.0005–0.01 a call)
- [X user mentions](https://feedmcp.com/apis/x/users/mentions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0005 per item ($0.0005–0.01 a call)
- [X thread](https://feedmcp.com/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0005 per item ($0.0005–0.025 a call)
- [X article](https://feedmcp.com/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X account search](https://feedmcp.com/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0006 per item ($0.0006–0.012 a call)
- [X video transcript](https://feedmcp.com/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the X post replies endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A post ID is the number after /status/ in a link; an account is the username after @ (without the @).

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `x.posts.replies.list`.

## Related answers & guides

- [Guide：How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/x/posts/replies/list/](https://feedmcp.com/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
