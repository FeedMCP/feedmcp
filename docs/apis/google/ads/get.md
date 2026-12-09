---
title: "Google ad API: $0.004 a call | FeedMCP"
description: "One ad in the Google Ads Transparency Center: headline, description, image, format, countries and first and last shown. $0.004 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/google/ads/get/"
---
[Data APIs](../../../apis.md) / [Google Ads Transparency](../../google.md)


# Google ad API

One ad in the Google Ads Transparency Center: headline, description, image, format, countries and first and last shown.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/google/ads/get` |
| ID | `google.ads.get` |
| Price | **$0.004** / call |
| Returns | One Ad object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Impressions are published only for political ads and some regions; elsewhere `impressions` is null.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `url` | string | <span class="nw">one of</span> | Ad link (adstransparency.google.com/advertiser/AR…/creative/CR…) |
| `id` | string | <span class="nw">one of</span> | "advertiser ID/creative ID", such as AR…/CR… |

## Returned fields

`data.item` is one Ad object, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Ad ID, which the library's ad endpoint takes: the library ID on Meta, "AR…/CR…" on Google, a number on LinkedIn and TikTok |
| `platform` | string | Library: meta, google, linkedin or tiktok |
| `url` | string \| null | Link to the ad in the library |
| `advertiser.id` | string \| null | Advertiser ID: the Facebook page ID on Meta, the AR… ID on Google; pass it to that library's advertiser ads |
| `advertiser.name` | string \| null | Advertiser name |
| `format` | string \| null | Format, such as image, video, text, dpa (dynamic product ads) or Carousel Ad |
| `headline` | string \| null | Headline |
| `text` | string \| null | Body copy |
| `cta` | string \| null | Call-to-action text, such as Shop now |
| `landing_url` | string \| null | Landing page |
| `images` | string[] | Image URLs |
| `videos` | string[] | Video URLs |
| `first_shown` | string \| null | First shown, ISO 8601, UTC |
| `last_shown` | string \| null | Last shown (today for ads still running) |
| `active` | boolean \| null | Still running (Meta only) |
| `placements` | string[] | Placements (Meta only): facebook, instagram, messenger, threads or audience_network |
| `countries` | string[] | Countries shown in, two-letter codes (when the library publishes them) |
| `impressions` | {min, max} \| null | Impression range (when the library publishes it; reach range on TikTok) |
| `paid_by` | string \| null | Who paid (LinkedIn, and political ads on Meta) |

## When you are charged

$0.004 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=google.ads.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/google/ads/get?url=https%3A%2F%2Fadstransparency.google.com%2Fadvertiser%2FAR08171864262113755137%2Fcreative%2FCR05503456503366942721" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google/ads/get",
    params={"url": "https://adstransparency.google.com/advertiser/AR08171864262113755137/creative/CR05503456503366942721"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google/ads/get?url=https%3A%2F%2Fadstransparency.google.com%2Fadvertiser%2FAR08171864262113755137%2Fcreative%2FCR05503456503366942721", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "google.ads.get",
  "params": {
    "url": "https://adstransparency.google.com/advertiser/AR08171864262113755137/creative/CR05503456503366942721"
  },
  "max_price": "0.004"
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
      "id": "AR08171864262113755137/CR05503456503366942721",
      "platform": "google",
      "url": "https://adstransparency.google.com/advertiser/AR08171864262113755137/creative/CR05503456503366942721",
      "advertiser": {
        "id": "AR08171864262113755137",
        "name": "Trail Outfitters Inc",
        "url": "https://example.com"
      },
      "format": "image",
      "headline": "Winter tents",
      "text": "Trail Outfitters",
      "cta": null,
      "landing_url": null,
      "images": [
        "https://encrypted-tbn2.gstatic.com/x"
      ],
      "videos": [],
      "first_shown": "2025-10-25T07:00:00.000Z",
      "last_shown": "2026-11-20T14:56:56.000Z",
      "active": null,
      "placements": [],
      "countries": [
        "US"
      ],
      "impressions": null,
      "paid_by": null
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "google.ads.get",
    "platform": "google",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "b69db20c20ba0c3f",
    "billing": {
      "charged": true,
      "amount": "0.004",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Google Ads Transparency endpoints

- [Google advertiser ads](https://feedmcp.com/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.004
- [Google advertiser search](https://feedmcp.com/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.004

## Questions

### How much does the Google ad endpoint cost?

$0.004 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

An advertiser is the AR… ID (find it with the advertiser search) or its domain; an ad is its link or "AR…/CR…".

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `google.ads.get`.

## Related answers & guides

- [Guide：Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API?](https://feedmcp.com/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I track competitor ads across Meta, Google, TikTok and LinkedIn with one API?](https://feedmcp.com/answers/track-competitor-ads-meta-google-tiktok-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/google/ads/get/](https://feedmcp.com/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
