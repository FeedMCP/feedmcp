---
title: "Xingtu creator search API: $0.006 a call | FeedMCP"
description: "Search Xingtu creators by name or content: followers, rates, expected views, interaction and completion rates, CPM and star index, 20 a page, with follower filters. $0.006 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/douyin/xingtu/creators/search/"
---
[Data APIs](../../../../apis.md) / [Douyin](../../../douyin.md)


# Xingtu creator search API

Search Xingtu creators by name or content: followers, rates, expected views, interaction and completion rates, CPM and star index, 20 a page, with follower filters.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/douyin/xingtu/creators/search` |
| ID | `douyin.xingtu.creators.search` |
| Price | **$0.006** / call |
| Returns | A page of Creator objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `prices` are the rates for 21–60s and 60s+ videos in CNY. With `by=content`, matches what creators posted in the last 180 days.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search terms |
| `by` | `name` / `content` | no | name (match the name) or content (match what they post); default `name` |
| `followers_min` | integer | no | Minimum followers |
| `followers_max` | integer | no | Maximum followers |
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

$0.006 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=douyin.xingtu.creators.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/douyin/xingtu/creators/search?keyword=%E9%9C%B2%E8%90%A5" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/douyin/xingtu/creators/search",
    params={"keyword": "露营"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/douyin/xingtu/creators/search?keyword=%E9%9C%B2%E8%90%A5", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "douyin.xingtu.creators.search",
  "params": {
    "keyword": "露营"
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
        "id": "6870168373221654531",
        "platform": "douyin",
        "name": "露营叔1",
        "avatar": "https://p26.douyinpic.com/a.jpeg",
        "gender": "male",
        "location": "浙江省 杭州市",
        "account_id": null,
        "handle": null,
        "url": "https://www.xingtu.cn/ad/creator/author-homepage/douyin-video/6870168373221654531",
        "tags": [
          "户外运动",
          "户外露营"
        ],
        "followers": 930662,
        "prices": [
          {
            "type": "21-60 秒视频",
            "price": 46800
          },
          {
            "type": "60 秒以上视频",
            "price": 87900
          }
        ],
        "metrics": {
          "expected_views": 182419,
          "views_median_30d": 150000,
          "interaction_rate_30d": 0.0152,
          "completion_rate_30d": 0.03,
          "cpm_21_60s": 49,
          "cpm_60s": null,
          "star_index": 67.47,
          "followers_change_30d": null
        }
      },
      {
        "id": "6870168373221654532",
        "platform": "douyin",
        "name": "露营叔2",
        "avatar": "https://p26.douyinpic.com/a.jpeg",
        "gender": "male",
        "location": "浙江省 杭州市",
        "account_id": null,
        "handle": null,
        "url": "https://www.xingtu.cn/ad/creator/author-homepage/douyin-video/6870168373221654532",
        "tags": [
          "户外运动",
          "户外露营"
        ],
        "followers": 930662,
        "prices": [
          {
            "type": "21-60 秒视频",
            "price": 46800
          },
          {
            "type": "60 秒以上视频",
            "price": 87900
          }
        ],
        "metrics": {
          "expected_views": 182419,
          "views_median_30d": 150000,
          "interaction_rate_30d": 0.0152,
          "completion_rate_30d": 0.03,
          "cpm_21_60s": 49,
          "cpm_60s": null,
          "star_index": 67.47,
          "followers_change_30d": null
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
    "endpoint": "douyin.xingtu.creators.search",
    "platform": "douyin",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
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

## Other Douyin endpoints

- [Douyin video](https://feedmcp.com/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin video comments](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin account](https://feedmcp.com/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin account videos](https://feedmcp.com/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin trending list](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin video search](https://feedmcp.com/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [Douyin comment replies](https://feedmcp.com/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin account search](https://feedmcp.com/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin account to Xingtu ID](https://feedmcp.com/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Xingtu creator profile](https://feedmcp.com/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006 ($0.07 on automatic fallback)
- [Xingtu creator rates](https://feedmcp.com/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [Xingtu creator follower profile](https://feedmcp.com/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Xingtu creator viewer profile](https://feedmcp.com/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Xingtu creator performance](https://feedmcp.com/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006 ($0.15 on automatic fallback)
- [Xingtu creator cost estimate](https://feedmcp.com/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [Xingtu creator content mix](https://feedmcp.com/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Xingtu creator videos](https://feedmcp.com/apis/douyin/xingtu/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Xingtu similar creators](https://feedmcp.com/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Xingtu video report](https://feedmcp.com/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Douyin keyword index](https://feedmcp.com/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [Douyin related keywords](https://feedmcp.com/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin keyword audience](https://feedmcp.com/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin live topics](https://feedmcp.com/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin high-index videos](https://feedmcp.com/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin creator core figures](https://feedmcp.com/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin creator audience (Ocean Engine)](https://feedmcp.com/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin creator top videos](https://feedmcp.com/apis/douyin/index/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin account daily figures](https://feedmcp.com/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin shop product](https://feedmcp.com/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [Douyin shop product search](https://feedmcp.com/apis/douyin/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0124

## Questions

### How much does the Xingtu creator search endpoint cost?

$0.006 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A video ID is the number after /video/; an account is the sec_user_id after /user/, not the Douyin handle.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `douyin.xingtu.creators.search`.

## Related answers & guides

- [Guide：Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Does Douyin Have an API? Python Guide to Search Videos, Views & Comments (2026)](https://feedmcp.com/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/douyin/xingtu/creators/search/](https://feedmcp.com/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
