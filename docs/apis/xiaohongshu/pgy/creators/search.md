---
title: "PGY blogger search API: $0.06 a call | FeedMCP"
description: "Find Xiaohongshu bloggers on PGY by note content or name: followers, picture and video rates, read and engagement medians, cost per read, video completion and follower growth, 20 a page. $0.06 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/"
---
[Data APIs](../../../../apis.md) / [Xiaohongshu (RedNote)](../../../xiaohongshu.md)


# PGY blogger search API

Find Xiaohongshu bloggers on PGY by note content or name: followers, picture and video rates, read and engagement medians, cost per read, video completion and follower growth, 20 a page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/xiaohongshu/pgy/creators/search` |
| ID | `xiaohongshu.pgy.creators.search` |
| Price | **$0.06** / call |
| Returns | A page of Creator objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> A PGY blogger ID is the Xiaohongshu user ID, so it works with the Xiaohongshu account and note endpoints. `prices` are the picture and video note rates in CNY.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Keyword |
| `by` | `content` / `name` | no | content (match their notes) or name; default `content` |
| `cursor` | string | no | Pagination cursor. Leave it out for the first page; pass page.next_cursor for the next. Each page is billed on its own |

## Returned fields

`data.items` is a list of Creator objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | The creator's ID on the marketing platform: the Xingtu ID on Douyin, the user ID on Xiaohongshu; every creator endpoint of that platform takes it |
| `platform` | string | Platform: douyin or xiaohongshu |
| `name` | string \| null | Name |
| `avatar` | string \| null | Avatar |
| `gender` | 'male' \| 'female' \| null | Gender |
| `location` | string \| null | Location |
| `account_id` | string \| null | The linked account ID (Douyin sec_user_id or Xiaohongshu user ID) for the account endpoints |
| `handle` | string \| null | Douyin handle or RED ID |
| `url` | string \| null | Creator page on Xingtu or PGY |
| `mcn` | string \| null | Agency (PGY profiles only) |
| `uid` | string \| null | Numeric Douyin uid (Xingtu only; the Ocean Engine creator endpoints take it) |
| `tags` | string[] | Content tags |
| `followers` | number \| null | Followers |
| `prices` | {type, price}[] | Rates in CNY: 21–60s and 60s+ videos on Xingtu (search results only; use the rates endpoint for all), picture and video notes on PGY |
| `metrics.expected_views` | number \| null | Expected views per video |
| `metrics.views_median_30d` | number \| null | Median views, last 30 days |
| `metrics.interaction_rate_30d` | number \| null | Interaction rate, last 30 days, 0–1 |
| `metrics.completion_rate_30d` | number \| null | Completion rate, last 30 days, 0–1 |
| `metrics.cpm_21_60s` | number \| null | Expected CPM for 21–60s videos (CNY) |
| `metrics.star_index` | number \| null | Xingtu star index |
| `metrics.read_median` | number \| null | PGY: median reads |
| `metrics.engagement_median` | number \| null | PGY: median engagements |
| `metrics.picture_read_cost` | number \| null | PGY: cost per read, picture notes (CNY) |

## When you are charged

$0.06 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=xiaohongshu.pgy.creators.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/xiaohongshu/pgy/creators/search?keyword=%E9%9C%B2%E8%90%A5" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/xiaohongshu/pgy/creators/search",
    params={"keyword": "露营"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/xiaohongshu/pgy/creators/search?keyword=%E9%9C%B2%E8%90%A5", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "xiaohongshu.pgy.creators.search",
  "params": {
    "keyword": "露营"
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
        "id": "612722f1000000000101d7ec",
        "platform": "xiaohongshu",
        "name": "山野博主1",
        "avatar": "https://sns-avatar-qc.xhscdn.com/a",
        "gender": "female",
        "location": "北京",
        "account_id": "612722f1000000000101d7ec",
        "handle": "aa1j11",
        "url": "https://pgy.xiaohongshu.com/solar/pre-trade/blogger-detail/612722f1000000000101d7ec",
        "tags": [
          "露营徒步",
          "户外爱好者"
        ],
        "followers": 14315,
        "prices": [
          {
            "type": "图文笔记",
            "price": 3500
          },
          {
            "type": "视频笔记",
            "price": 6000
          }
        ],
        "metrics": {
          "likes_and_saves": null,
          "sponsored_notes": null,
          "read_median": 2517,
          "engagement_median": 158,
          "picture_read_cost": 1.44,
          "video_read_cost": null,
          "video_completion_rate": 0.062,
          "followers_growth_rate_30d": 0.046,
          "active_followers_rate": null
        }
      },
      {
        "id": "612722f1000000000102d7ec",
        "platform": "xiaohongshu",
        "name": "山野博主2",
        "avatar": "https://sns-avatar-qc.xhscdn.com/a",
        "gender": "female",
        "location": "北京",
        "account_id": "612722f1000000000102d7ec",
        "handle": "aa1j12",
        "url": "https://pgy.xiaohongshu.com/solar/pre-trade/blogger-detail/612722f1000000000102d7ec",
        "tags": [
          "露营徒步",
          "户外爱好者"
        ],
        "followers": 14315,
        "prices": [
          {
            "type": "图文笔记",
            "price": 3500
          },
          {
            "type": "视频笔记",
            "price": 6000
          }
        ],
        "metrics": {
          "likes_and_saves": null,
          "sponsored_notes": null,
          "read_median": 2517,
          "engagement_median": 158,
          "picture_read_cost": 1.44,
          "video_read_cost": null,
          "video_completion_rate": 0.062,
          "followers_growth_rate_30d": 0.046,
          "active_followers_rate": null
        }
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "xiaohongshu.pgy.creators.search",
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
- [PGY blogger profile](https://feedmcp.com/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger overview](https://feedmcp.com/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger note performance](https://feedmcp.com/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger daily figures](https://feedmcp.com/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger follower profile](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger follower quality](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger follower history](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [PGY blogger notes](https://feedmcp.com/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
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

### How much does the PGY blogger search endpoint cost?

$0.06 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A note ID is the part after /explore/ in a note link; a share link (xhslink.com) works too.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `xiaohongshu.pgy.creators.search`.

## Related answers & guides

- [Guide：Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Xiaohongshu (RedNote) API in Python (2026): No Cookies](https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/](https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
