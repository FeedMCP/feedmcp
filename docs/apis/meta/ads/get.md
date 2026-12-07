---
title: "Meta ad API: $0.004 a call | FeedMCP"
description: "One ad in the Meta Ad Library: advertiser, copy, headline, images and videos, landing page, run dates, placements and whether it is still running. $0.004 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/meta/ads/get/"
---
[Data APIs](../../../apis.md) / [Meta Ad Library](../../meta.md)


# Meta ad API

One ad in the Meta Ad Library: advertiser, copy, headline, images and videos, landing page, run dates, placements and whether it is still running.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/meta/ads/get` |
| ID | `meta.ads.get` |
| Price | **$0.004** / call |
| Returns | One Ad object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | Library ID (the number after id= in the link) |
| `url` | string | <span class="nw">one of</span> | Library link (facebook.com/ads/library/?id=…) |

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

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=meta.ads.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/meta/ads/get?id=1193112469566052" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/meta/ads/get",
    params={"id": "1193112469566052"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/meta/ads/get?id=1193112469566052", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "meta.ads.get",
  "params": {
    "id": "1193112469566052"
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
      "id": "1193112469566051",
      "platform": "meta",
      "url": "https://www.facebook.com/ads/library/?id=1193112469566051",
      "advertiser": {
        "id": "22437985072",
        "name": "Trail Outfitters",
        "avatar": "https://scontent.xx.fbcdn.net/a.jpg",
        "url": "https://www.facebook.com/trailoutfitters/"
      },
      "format": "image",
      "headline": "Winter tents, 20% off 1",
      "text": "Stay warm on the trail this winter.",
      "cta": "Shop now",
      "landing_url": "https://example.com/tents",
      "images": [
        "https://scontent.xx.fbcdn.net/ad.jpg"
      ],
      "videos": [],
      "first_shown": "2025-10-19T21:06:40.000Z",
      "last_shown": "2025-11-18T21:06:40.000Z",
      "active": true,
      "placements": [
        "facebook",
        "instagram"
      ],
      "countries": [],
      "impressions": null,
      "paid_by": null
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "meta.ads.get",
    "platform": "meta",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0afc70419fa17b4",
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

## Other Meta Ad Library endpoints

- [Meta ad search](https://feedmcp.com/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.004
- [Meta advertiser ads](https://feedmcp.com/apis/meta/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.004
- [Meta advertiser search](https://feedmcp.com/apis/meta/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.004
- [Meta ad transcript](https://feedmcp.com/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the Meta ad endpoint cost?

$0.004 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

An ad is the number after id= in a library link; an advertiser is its Facebook page ID (advertiser.id in an ad, or use the advertiser search).

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `meta.ads.get`.

## Related answers & guides

- [Guide：Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API?](https://feedmcp.com/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/meta/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/meta/ads/get/](https://feedmcp.com/apis/meta/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
