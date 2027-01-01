---
title: "TikTok Shop categories API: $0.003 a call | FeedMCP"
description: "Every first- and second-level TikTok Shop category, about 240: ID, English name, parent, link and image; the ID goes straight into the category products endpoint and is the same in every country store. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/tiktok/shop/categories/list/"
---
[Data APIs](../../../../apis.md) / [TikTok](../../../tiktok.md)


# TikTok Shop categories API

Every first- and second-level TikTok Shop category, about 240: ID, English name, parent, link and image; the ID goes straight into the category products endpoint and is the same in every country store.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/tiktok/shop/categories/list` |
| ID | `tiktok.shop.categories.list` |
| Price | **$0.003** / call |
| Returns | A page of Product category objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Every first- and second-level category in one call, without third-level ones or further pages. Pass `id` as `category_id` to the category products endpoint to see what is for sale.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `parent_id` | string | no | Only the subcategories of one top-level category: pass its ID; leave it out for all of them |

## Returned fields

`data.items` is a list of Product category objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Category ID; pass it as category_id to the category products endpoint |
| `platform` | string | Platform: tiktok |
| `name` | string | Category name, in English |
| `parent_id` | string \| null | ID of the parent category; null for top-level ones |
| `level` | number \| null | Level, 1 or 2 |
| `url` | string \| null | Category page link |
| `image` | string \| null | Category picture |

## When you are charged

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=tiktok.shop.categories.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/tiktok/shop/categories/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/tiktok/shop/categories/list",
    params={},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/tiktok/shop/categories/list", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "tiktok.shop.categories.list",
  "params": {},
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
        "id": "601450",
        "platform": "tiktok",
        "name": "Beauty & Personal Care",
        "parent_id": null,
        "level": 1,
        "url": "https://shop.tiktok.com/us/c/beauty-personal-care/601450",
        "image": null
      },
      {
        "id": "848648",
        "platform": "tiktok",
        "name": "Makeup",
        "parent_id": "601450",
        "level": 2,
        "url": "https://shop.tiktok.com/us/c/makeup/848648",
        "image": null
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "tiktok.shop.categories.list",
    "platform": "tiktok",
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

## Other TikTok endpoints

- [TikTok video search](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok video](https://feedmcp.com/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok video comments](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok profile](https://feedmcp.com/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok account videos](https://feedmcp.com/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok trending searches](https://feedmcp.com/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok ad search](https://feedmcp.com/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [TikTok ad](https://feedmcp.com/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [TikTok Shop product search](https://feedmcp.com/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [TikTok Shop product](https://feedmcp.com/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [TikTok Shop product reviews](https://feedmcp.com/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [TikTok Shop seller products](https://feedmcp.com/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [TikTok Shop best sellers](https://feedmcp.com/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok Shop category products](https://feedmcp.com/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok Shop creator](https://feedmcp.com/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok comment replies](https://feedmcp.com/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok account search](https://feedmcp.com/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok transcript](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the TikTok Shop categories endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A video ID is the number after /video/ in a video link; an account is the username after @ (without the @); a TikTok Shop product is the number after /pdp/, a shop is shop.id in a product.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `tiktok.shop.categories.list`.

## Related answers & guides

- [Guide：Instagram Reels & TikTok Shop API in Python (2026): AI Transcripts, Hashtags & Verified Buyer Reviews](https://feedmcp.com/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/tiktok/shop/categories/list/](https://feedmcp.com/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
