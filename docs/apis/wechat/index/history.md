---
title: "WeChat Index API: $0.22 a call | FeedMCP"
description: "A keyword’s WeChat Index for each of the last 30 days (WeChat’s score of attention across search, articles, Moments and more). $0.22 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/wechat/index/history/"
---
[Data APIs](../../../apis.md) / [WeChat Search](../../wechat.md)


# WeChat Index API

A keyword’s WeChat Index for each of the last 30 days (WeChat’s score of attention across search, articles, Moments and more).

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/wechat/index/history` |
| ID | `wechat.index.history` |
| Price | **$0.22** / call |
| Returns | A page of Stats objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> The WeChat Index scores attention across search, articles, Moments and more; it is not a search count and does not compare with Douyin or Xiaohongshu indexes.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |

## Returned fields

`data.items` is a list of Stats objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `platform` | string | Platform |
| `subject_id` | string | Whose figures these are: creator ID or keyword |
| `period` | string \| null | Period covered; for day-by-day lists, the day (YYYY-MM-DD) |
| `metrics` | object | The figures, named on each endpoint page; rates are 0–1 and money is CNY |

## When you are charged

$0.22 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=wechat.index.history&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/wechat/index/history?keyword=%E9%9C%B2%E8%90%A5" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/wechat/index/history",
    params={"keyword": "露营"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/wechat/index/history?keyword=%E9%9C%B2%E8%90%A5", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "wechat.index.history",
  "params": {
    "keyword": "露营"
  },
  "max_price": "0.22"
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
        "platform": "wechat",
        "subject_id": "露营",
        "period": "2026-10-21",
        "metrics": {
          "wechat_index": 40151387
        }
      },
      {
        "platform": "wechat",
        "subject_id": "露营",
        "period": "2026-10-22",
        "metrics": {
          "wechat_index": 37891247
        }
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "wechat.index.history",
    "platform": "wechat",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "b867e3038821c5a3",
    "billing": {
      "charged": true,
      "amount": "0.22",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other WeChat Search endpoints

- [WeChat account search](https://feedmcp.com/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03 ($0.05 on automatic fallback)
- [WeChat Search suggestions](https://feedmcp.com/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.22

## Questions

### How much does the WeChat Index endpoint cost?

$0.22 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

Just pass a keyword. Official accounts come back with their gh_… ID, Channels accounts with v2_…@finder, mini programs with their gh_… ID.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `wechat.index.history`.

## Related answers & guides

- [Guide：WeChat Channels API in Python (2026): Track Creator Videos, Comments & Live Replays](https://feedmcp.com/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I let ChatGPT, Claude or other AI read WeChat Official Account articles, read counts and comments?](https://feedmcp.com/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export a WeChat Official Account's article history and full text?](https://feedmcp.com/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [wewe-rss / we-mp-rss keeps breaking—what is a stable WeChat Official Account API alternative?](https://feedmcp.com/answers/wewe-rss-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/wechat/index/history/](https://feedmcp.com/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
