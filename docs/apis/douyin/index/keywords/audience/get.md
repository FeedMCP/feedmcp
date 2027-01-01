---
title: "Douyin keyword audience API: $0.003 a call | FeedMCP"
description: "Who searches and watches a keyword on Douyin: age, gender, province, city, city tier and interests, with share and TGI. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/douyin/index/keywords/audience/get/"
---
[Data APIs](../../../../../apis.md) / [Douyin](../../../../douyin.md)


# Douyin keyword audience API

Who searches and watches a keyword on Douyin: age, gender, province, city, city tier and interests, with share and TGI.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/douyin/index/keywords/audience/get` |
| ID | `douyin.index.keywords.audience.get` |
| Price | **$0.003** / call |
| Returns | A page of Breakdown objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Keyword |
| `start_date` | string | no | Start date, YYYYMMDD or YYYY-MM-DD; defaults to the last 30 days |
| `end_date` | string | no | End date, default yesterday |

## Returned fields

`data.items` is a list of Breakdown objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `platform` | string | Platform |
| `dimension` | string | Dimension: gender, age, province, city, city_tier, device, interest, crowd (consumer groups) or content |
| `title` | string \| null | The platform's name for it, such as 年龄分布 |
| `summary` | string \| null | The one-line summary the platform gives |
| `items` | {label, value, share, tgi}[] | Count, share (0–1) and TGI (100 is average, above means stronger preference; Ocean Engine only) per item, largest first |

## When you are charged

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=douyin.index.keywords.audience.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/douyin/index/keywords/audience/get?keyword=%E9%9C%B2%E8%90%A5" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/douyin/index/keywords/audience/get",
    params={"keyword": "露营"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/douyin/index/keywords/audience/get?keyword=%E9%9C%B2%E8%90%A5", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "douyin.index.keywords.audience.get",
  "params": {
    "keyword": "露营"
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
        "platform": "douyin",
        "dimension": "gender",
        "title": "性别",
        "summary": null,
        "items": [
          {
            "label": "男",
            "value": null,
            "share": 0.58,
            "tgi": 117.9
          },
          {
            "label": "女",
            "value": null,
            "share": 0.42,
            "tgi": 82.6
          }
        ]
      },
      {
        "platform": "douyin",
        "dimension": "age",
        "title": "年龄",
        "summary": null,
        "items": [
          {
            "label": "31-40",
            "value": null,
            "share": 0.35,
            "tgi": 125.7
          }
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
    "endpoint": "douyin.index.keywords.audience.get",
    "platform": "douyin",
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
- [Xingtu creator search](https://feedmcp.com/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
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
- [Douyin live topics](https://feedmcp.com/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin high-index videos](https://feedmcp.com/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin creator core figures](https://feedmcp.com/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin creator audience (Ocean Engine)](https://feedmcp.com/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin creator top videos](https://feedmcp.com/apis/douyin/index/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin account daily figures](https://feedmcp.com/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Douyin shop product](https://feedmcp.com/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.025
- [Douyin shop product search](https://feedmcp.com/apis/douyin/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0124

## Questions

### How much does the Douyin keyword audience endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A video ID is the number after /video/; an account is the sec_user_id after /user/, not the Douyin handle.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `douyin.index.keywords.audience.get`.

## Related answers & guides

- [Guide：Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Does Douyin Have an API? Python Guide to Search Videos, Views & Comments (2026)](https://feedmcp.com/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/douyin/index/keywords/audience/get/](https://feedmcp.com/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
