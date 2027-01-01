---
title: "WeChat article comment replies API: $0.03 a call | FeedMCP"
description: "Replies under one comment on a WeChat article, including the author’s: text, time and author. $0.03 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/wechat_mp/articles/comments/replies/list/"
---
[Data APIs](../../../../../apis.md) / [WeChat Official Accounts](../../../../wechat_mp.md)


# WeChat article comment replies API

Replies under one comment on a WeChat article, including the author’s: text, time and author.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/wechat_mp/articles/comments/replies/list` |
| ID | `wechat_mp.articles.comments.replies.list` |
| Price | **$0.03** / call |
| Returns | A page of Comment objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Replies have no ID of their own, so `id` is "comment ID_number"; repliers come with a name only, and the author’s replies carry the account name.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | yes | Comment ID (id in the comment list) |
| `url` | string | yes | Link of the article the comment is on |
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

$0.03 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=wechat_mp.articles.comments.replies.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/wechat_mp/articles/comments/replies/list?id=1354155256593778268&url=https%3A%2F%2Fmp.weixin.qq.com%2Fs%2FThx71HsN1eDil50FGA5tjQ" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/wechat_mp/articles/comments/replies/list",
    params={"id": "1354155256593778268","url": "https://mp.weixin.qq.com/s/Thx71HsN1eDil50FGA5tjQ"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/wechat_mp/articles/comments/replies/list?id=1354155256593778268&url=https%3A%2F%2Fmp.weixin.qq.com%2Fs%2FThx71HsN1eDil50FGA5tjQ", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "wechat_mp.articles.comments.replies.list",
  "params": {
    "id": "1354155256593778268",
    "url": "https://mp.weixin.qq.com/s/Thx71HsN1eDil50FGA5tjQ"
  },
  "max_price": "0.03"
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
        "id": "1354155256593778268_1",
        "platform": "wechat_mp",
        "text": "谢谢支持",
        "created_at": "2025-11-18T21:05:40.000Z",
        "author": {
          "id": null,
          "name": "作者"
        },
        "likes": null,
        "reply_count": null
      },
      {
        "id": "1354155256593778268_2",
        "platform": "wechat_mp",
        "text": "同问",
        "created_at": "2025-11-18T21:06:10.000Z",
        "author": {
          "id": null,
          "name": "读者甲"
        },
        "likes": null,
        "reply_count": null
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "wechat_mp.articles.comments.replies.list",
    "platform": "wechat_mp",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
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

## Other WeChat Official Accounts endpoints

- [WeChat article full text](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03 ($0.05 / $0.06 / $0.08 on automatic fallback)
- [WeChat article reads and engagement](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03 ($0.05 on automatic fallback)
- [WeChat article comments](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [WeChat Official Account profile](https://feedmcp.com/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [WeChat Official Account articles](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03 ($0.06 on automatic fallback)
- [WeChat article search](https://feedmcp.com/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03 ($0.11 on automatic fallback)
- [WeChat account owner](https://feedmcp.com/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.22

## Questions

### How much does the WeChat article comment replies endpoint cost?

$0.03 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

Articles take an mp.weixin.qq.com link; accounts take the gh_… ID or the WeChat ID.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `wechat_mp.articles.comments.replies.list`.

## Related answers & guides

- [Guide：Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I let ChatGPT, Claude or other AI read WeChat Official Account articles, read counts and comments?](https://feedmcp.com/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/wechat_mp/articles/comments/replies/list/](https://feedmcp.com/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
