---
title: "Xingtu creator performance API: from $0.006 a call | FeedMCP"
description: "A creator's recent videos: median views, average likes, comments and shares, interaction and completion rates, average watch time, expected CPM and CPE. $0.006 ($0.15 on automatic fallback). Automatic routing respects your balance and key cap. Trial accounts may use a higher tier first. Set X-Max-Price or max_price to 0.006 for base rates only. Failures are free. No data is free."
canonical: "https://feedmcp.com/apis/douyin/xingtu/creators/metrics/"
---
[Data APIs](../../../../apis.md) / [Douyin](../../../douyin.md)


# Xingtu creator performance API

A creator's recent videos: median views, average likes, comments and shares, interaction and completion rates, average watch time, expected CPM and CPE.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/douyin/xingtu/creators/metrics` |
| ID | `douyin.xingtu.creators.metrics` |
| Price | **$0.006 ($0.15 on automatic fallback)** |
| Returns | One Stats object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> `metrics`: videos counted, views_median, average_likes / average_comments / average_shares, average_watch_seconds, interaction_rate and completion_rate (0–1), and expected cpm_21_60s / cpm_60s / cpe_21_60s / cpe_60s in CNY.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | yes | Xingtu creator ID (from douyin.xingtu.creators.lookup or the creator search) |

## Returned fields

`data.item` is one Stats object, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `platform` | string | Platform |
| `subject_id` | string | Whose figures these are: creator ID or keyword |
| `period` | string \| null | Period covered; for day-by-day lists, the day (YYYY-MM-DD) |
| `metrics` | object | The figures, named on each endpoint page; rates are 0–1 and money is CNY |

## When you are charged

$0.006 ($0.15 on automatic fallback). Automatic routing respects your balance and key cap. Trial accounts may use a higher tier first. Set X-Max-Price or max_price to 0.006 for base rates only. Failures are free. No data is free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=douyin.xingtu.creators.metrics&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/douyin/xingtu/creators/metrics?id=7439277672863105076" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/douyin/xingtu/creators/metrics",
    params={"id": "7439277672863105076"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/douyin/xingtu/creators/metrics?id=7439277672863105076", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "douyin.xingtu.creators.metrics",
  "params": {
    "id": "7439277672863105076"
  },
  "max_price": "0.15"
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
      "platform": "douyin",
      "subject_id": "7439277672863105076",
      "period": null,
      "metrics": {
        "videos": 12,
        "views_median": 812414,
        "average_likes": 10043,
        "average_comments": 202,
        "average_shares": 5332,
        "average_watch_seconds": 24.2,
        "interaction_rate": 0.0085,
        "completion_rate": 0.0765,
        "cpm_21_60s": 10.13,
        "cpm_60s": 11.12,
        "cpe_21_60s": 1.15,
        "cpe_60s": 1.26
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "douyin.xingtu.creators.metrics",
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
- [Xingtu creator search](https://feedmcp.com/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Xingtu creator profile](https://feedmcp.com/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006 ($0.07 on automatic fallback)
- [Xingtu creator rates](https://feedmcp.com/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.06
- [Xingtu creator follower profile](https://feedmcp.com/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Xingtu creator viewer profile](https://feedmcp.com/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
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

### How much does the Xingtu creator performance endpoint cost?

$0.006 ($0.15 on automatic fallback). Automatic routing respects your balance and key cap. Trial accounts may use a higher tier first. Set X-Max-Price or max_price to 0.006 for base rates only. Failures are free. No data is free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A video ID is the number after /video/; an account is the sec_user_id after /user/, not the Douyin handle.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `douyin.xingtu.creators.metrics`.

## Related answers & guides

- [Guide：Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Does Douyin Have an API? Python Guide to Search Videos, Views & Comments (2026)](https://feedmcp.com/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/douyin/xingtu/creators/metrics/](https://feedmcp.com/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
