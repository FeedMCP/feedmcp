---
title: "WeChat article reads and engagement API: from $0.03 a call | FeedMCP"
description: "Reads, likes, \"wow\"s, shares and comments of one WeChat article. $0.03 ($0.05 on automatic fallback). Automatic routing respects your balance and key cap. Trial accounts may use a higher tier first. Set X-Max-Price or max_price to 0.03 for base rates only. Failures are free. No data is free."
canonical: "https://feedmcp.com/apis/wechat_mp/articles/stats/"
---
[Data APIs](../../../apis.md) / [WeChat Official Accounts](../../wechat_mp.md)


# WeChat article reads and engagement API

Reads, likes, "wow"s, shares and comments of one WeChat article.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/wechat_mp/articles/stats` |
| ID | `wechat_mp.articles.stats` |
| Price | **$0.03 ($0.05 on automatic fallback)** |
| Returns | One Article stats object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> WeChat is slow to answer (3–10 s); set your client timeout to 30 s.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `url` | string | yes | Article link |

## Returned fields

`data.item` is one Article stats object, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `platform` | string | Platform |
| `url` | string | Article link |
| `reads` | number \| null | Reads |
| `likes` | number \| null | Likes |
| `wows` | number \| null | "Wow" count |
| `shares` | number \| null | Shares |
| `favorites` | number \| null | Saves |
| `comments` | number \| null | Comments |

## When you are charged

$0.03 ($0.05 on automatic fallback). Automatic routing respects your balance and key cap. Trial accounts may use a higher tier first. Set X-Max-Price or max_price to 0.03 for base rates only. Failures are free. No data is free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=wechat_mp.articles.stats&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/wechat_mp/articles/stats?url=https%3A%2F%2Fmp.weixin.qq.com%2Fs%2Fxxxxxxxx" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/wechat_mp/articles/stats",
    params={"url": "https://mp.weixin.qq.com/s/xxxxxxxx"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/wechat_mp/articles/stats?url=https%3A%2F%2Fmp.weixin.qq.com%2Fs%2Fxxxxxxxx", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "wechat_mp.articles.stats",
  "params": {
    "url": "https://mp.weixin.qq.com/s/xxxxxxxx"
  },
  "max_price": "0.05"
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
      "platform": "wechat_mp",
      "url": "https://mp.weixin.qq.com/s/xxxxxxxx",
      "reads": 15234,
      "likes": 210,
      "wows": 356,
      "shares": 98,
      "favorites": 77,
      "comments": 41
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "wechat_mp.articles.stats",
    "platform": "wechat_mp",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "86e97e91c0c2a91a",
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
- [WeChat article comments](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [WeChat Official Account profile](https://feedmcp.com/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [WeChat Official Account articles](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03 ($0.06 on automatic fallback)
- [WeChat article comment replies](https://feedmcp.com/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [WeChat article search](https://feedmcp.com/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03 ($0.05 / $0.11 on automatic fallback)
- [WeChat account owner](https://feedmcp.com/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.22

## Questions

### How much does the WeChat article reads and engagement endpoint cost?

$0.03 ($0.05 on automatic fallback). Automatic routing respects your balance and key cap. Trial accounts may use a higher tier first. Set X-Max-Price or max_price to 0.03 for base rates only. Failures are free. No data is free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

Articles take an mp.weixin.qq.com link; accounts take the gh_… ID or the WeChat ID.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `wechat_mp.articles.stats`.

## Related answers & guides

- [Guide：Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I let ChatGPT, Claude or other AI read WeChat Official Account articles, read counts and comments?](https://feedmcp.com/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/wechat_mp/articles/stats/](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
