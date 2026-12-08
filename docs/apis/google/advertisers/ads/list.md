---
title: "Google advertiser ads API: $0.004 a call | FeedMCP"
description: "An advertiser's ads in the Google Ads Transparency Center: format (text, image, video), first and last shown, preview, 40 a page; filter by country and format. $0.004 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/google/advertisers/ads/list/"
---
[Data APIs](../../../../apis.md) / [Google Ads Transparency](../../../google.md)


# Google advertiser ads API

An advertiser's ads in the Google Ads Transparency Center: format (text, image, video), first and last shown, preview, 40 a page; filter by country and format.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/google/advertisers/ads/list` |
| ID | `google.advertisers.ads.list` |
| Price | **$0.004** / call |
| Returns | A page of Ad objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> The list has format, dates and preview only; use the ad endpoint for headline, description and countries.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Advertiser ID (starts with AR; find it with the advertiser search) |
| `domain` | string | <span class="nw">one of</span> | The advertiser's domain, such as rei.com |
| `country` | string | no | Only ads shown in this country, as a two-letter code such as US, GB or DE; leave it out for all countries |
| `format` | `all` / `text` / `image` / `video` | no | Format: all, text, image or video; default `all` |
| `cursor` | string | no | Pagination cursor. Leave it out for the first page; pass page.next_cursor for the next. Each page is billed on its own |

## Returned fields

`data.items` is a list of Ad objects, with the same fields on every platform:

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

$0.004 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=google.advertisers.ads.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/google/advertisers/ads/list?id=AR08171864262113755137" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/google/advertisers/ads/list",
    params={"id": "AR08171864262113755137"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/google/advertisers/ads/list?id=AR08171864262113755137", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "google.advertisers.ads.list",
  "params": {
    "id": "AR08171864262113755137"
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
    "items": [
      {
        "id": "AR08171864262113755137/CR05503456503366942721",
        "platform": "google",
        "url": "https://adstransparency.google.com/advertiser/AR08171864262113755137/creative/CR05503456503366942721",
        "advertiser": {
          "id": "AR08171864262113755137",
          "name": "Trail Outfitters Inc",
          "url": "https://example.com"
        },
        "format": "image",
        "headline": null,
        "text": null,
        "cta": null,
        "landing_url": null,
        "images": [],
        "videos": [],
        "first_shown": "2025-10-25T07:00:00.000Z",
        "last_shown": "2026-11-20T14:56:56.000Z",
        "active": null,
        "placements": [],
        "countries": [],
        "impressions": null,
        "paid_by": null
      },
      {
        "id": "AR08171864262113755137/CR05503456503366942722",
        "platform": "google",
        "url": "https://adstransparency.google.com/advertiser/AR08171864262113755137/creative/CR05503456503366942722",
        "advertiser": {
          "id": "AR08171864262113755137",
          "name": "Trail Outfitters Inc",
          "url": "https://example.com"
        },
        "format": "image",
        "headline": null,
        "text": null,
        "cta": null,
        "landing_url": null,
        "images": [],
        "videos": [],
        "first_shown": "2025-10-25T07:00:00.000Z",
        "last_shown": "2026-11-20T14:56:56.000Z",
        "active": null,
        "placements": [],
        "countries": [],
        "impressions": null,
        "paid_by": null
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "google.advertisers.ads.list",
    "platform": "google",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "3ead3b299b6e8fb7",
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

- [Google ad](https://feedmcp.com/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.004
- [Google advertiser search](https://feedmcp.com/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.004

## Questions

### How much does the Google advertiser ads endpoint cost?

$0.004 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

An advertiser is the AR… ID (find it with the advertiser search) or its domain; an ad is its link or "AR…/CR…".

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `google.advertisers.ads.list`.

## Related answers & guides

- [Guide：Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API?](https://feedmcp.com/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I track competitor ads across Meta, Google, TikTok and LinkedIn with one API?](https://feedmcp.com/answers/track-competitor-ads-meta-google-tiktok-linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/google/advertisers/ads/list/](https://feedmcp.com/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
