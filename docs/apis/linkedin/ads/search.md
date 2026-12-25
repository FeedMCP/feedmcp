---
title: "LinkedIn ad search API: $0.006 a call | FeedMCP"
description: "Search the LinkedIn Ad Library by keyword or company: advertiser, copy, headline, images and videos, ad type and payer, 24 a page; filter by country. $0.006 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/linkedin/ads/search/"
---
[Data APIs](../../../apis.md) / [LinkedIn](../../linkedin.md)


# LinkedIn ad search API

Search the LinkedIn Ad Library by keyword or company: advertiser, copy, headline, images and videos, ad type and payer, 24 a page; filter by country.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/linkedin/ads/search` |
| ID | `linkedin.ads.search` |
| Price | **$0.006** / call |
| Returns | A page of Ad objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 24 a page. LinkedIn shows run dates and impressions only on some ads, mostly those shown in the EU.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | <span class="nw">one of</span> | Search keyword |
| `company` | string | <span class="nw">one of</span> | Name of the company that advertises |
| `country` | string | no | Only ads shown in these countries, two-letter codes separated by commas, such as US,CA |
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

$0.006 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=linkedin.ads.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/linkedin/ads/search?company=Microsoft" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/linkedin/ads/search",
    params={"company": "Microsoft"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/linkedin/ads/search?company=Microsoft", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "linkedin.ads.search",
  "params": {
    "company": "Microsoft"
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
        "id": "1691801521",
        "platform": "linkedin",
        "url": "https://www.linkedin.com/ad-library/detail/1691801521",
        "advertiser": {
          "id": "1035",
          "name": "Trail Outfitters",
          "avatar": "https://media.licdn.com/logo.png",
          "url": "https://www.linkedin.com/company/1035"
        },
        "format": "Single Image Ad",
        "headline": null,
        "text": "See what is new in our winter line 1",
        "cta": null,
        "landing_url": null,
        "images": [
          "https://media.licdn.com/ad.jpg"
        ],
        "videos": [],
        "first_shown": null,
        "last_shown": null,
        "active": null,
        "placements": [],
        "countries": [],
        "impressions": null,
        "paid_by": "Trail Outfitters"
      },
      {
        "id": "1691801522",
        "platform": "linkedin",
        "url": "https://www.linkedin.com/ad-library/detail/1691801522",
        "advertiser": {
          "id": "1035",
          "name": "Trail Outfitters",
          "avatar": "https://media.licdn.com/logo.png",
          "url": "https://www.linkedin.com/company/1035"
        },
        "format": "Single Image Ad",
        "headline": null,
        "text": "See what is new in our winter line 2",
        "cta": null,
        "landing_url": null,
        "images": [
          "https://media.licdn.com/ad.jpg"
        ],
        "videos": [],
        "first_shown": null,
        "last_shown": null,
        "active": null,
        "placements": [],
        "countries": [],
        "impressions": null,
        "paid_by": "Trail Outfitters"
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "linkedin.ads.search",
    "platform": "linkedin",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "78a30834bab340f8",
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

## Other LinkedIn endpoints

- [LinkedIn post search](https://feedmcp.com/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [LinkedIn post](https://feedmcp.com/apis/linkedin/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [LinkedIn profile](https://feedmcp.com/apis/linkedin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [LinkedIn company](https://feedmcp.com/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [LinkedIn company posts](https://feedmcp.com/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [LinkedIn ad](https://feedmcp.com/apis/linkedin/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [LinkedIn video transcript](https://feedmcp.com/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the LinkedIn ad search endpoint cost?

$0.006 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A person is the part after /in/, a company the part after /company/; a post is its link or its activity number.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `linkedin.ads.search`.

## Related answers & guides

- [Guide：LinkedIn Public Data & Ad Library API in Python (2026): No Login, No Cookies, Commercial-Safe](https://feedmcp.com/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I export ads from Meta, Google, LinkedIn and TikTok Ad Libraries via API?](https://feedmcp.com/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [youtube-transcript-api is blocked on my cloud server IP—how do I fix it?](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/linkedin/ads/search/](https://feedmcp.com/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
