---
title: "Backlinks in detail API: $0.0775 a call | FeedMCP"
description: "Who links to a website or a single page: up to 100 linking sites, one link each, with the source page, anchor text, dofollow or not, first and last seen, how strong the source is and a spam score. $0.0775 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/seo/domains/backlinks/list/"
---
[Data APIs](../../../../apis.md) / [SEO Keywords & Backlinks](../../../seo.md)


# Backlinks in detail API

Who links to a website or a single page: up to 100 linking sites, one link each, with the source page, anchor text, dofollow or not, first and last seen, how strong the source is and a spam score.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/seo/domains/backlinks/list` |
| ID | `seo.domains.backlinks.list` |
| Price | **$0.0775** / call |
| Returns | A page of Backlink objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Pass either `domain` or `url`. Each source site is listed once, and `links_from_domain` says how many links it gives in all. No further pages. For a quick look `ahrefs.domains.backlinks.list` is cheaper. A lookup that finds no data is still charged.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `domain` | string | <span class="nw">one of</span> | Domain of a website, such as nike.com, for links to the whole site |
| `url` | string | <span class="nw">one of</span> | Full address of a page, for links to that page alone |

## Returned fields

`data.items` is a list of Backlink objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `source_url / source_title` | string / string \| null | The page the link is on, and its title |
| `source_domain` | string \| null | Domain of the source |
| `target_url` | string \| null | The page it points to |
| `anchor` | string \| null | Anchor text; usually null for image links |
| `platform` | string | Where the data comes from: ahrefs or seo |
| `domain_rank / page_rank` | number \| null | Strength of the source site and the source page, 0–1000 |
| `links_from_domain` | number \| null | How many links that site gives in all; only one is listed |
| `dofollow` | boolean \| null | Whether the link is dofollow |
| `link_type` | string \| null | anchor, image, redirect, canonical or other |
| `spam_score` | number \| null | Spam score of the source page, 0–100; higher is more suspicious |
| `language / country` | string \| null | Language and country of the source page |
| `first_seen_at / last_seen_at` | string \| null | When the link was first and last seen, ISO 8601 |

## When you are charged

$0.0775 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=seo.domains.backlinks.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/seo/domains/backlinks/list?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/seo/domains/backlinks/list",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/seo/domains/backlinks/list?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "seo.domains.backlinks.list",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.0775"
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
        "platform": "seo",
        "source_url": "https://www.example.org/gear-guide",
        "source_title": "Gear guide",
        "source_domain": "example.org",
        "target_url": "https://example.com/",
        "anchor": "Example Outdoor",
        "domain_rank": 525,
        "page_rank": 456,
        "links_from_domain": 7,
        "dofollow": true,
        "link_type": "anchor",
        "spam_score": 2,
        "language": "en",
        "country": "US",
        "first_seen_at": "2025-04-18T08:49:57.000Z",
        "last_seen_at": "2025-11-18T11:34:41.000Z"
      },
      {
        "platform": "seo",
        "source_url": "https://www.example.net/gear-guide",
        "source_title": "Gear guide",
        "source_domain": "example.net",
        "target_url": "https://example.com/",
        "anchor": "Example Outdoor",
        "domain_rank": 525,
        "page_rank": 456,
        "links_from_domain": 6,
        "dofollow": false,
        "link_type": "anchor",
        "spam_score": 2,
        "language": "en",
        "country": "US",
        "first_seen_at": "2025-04-18T08:49:57.000Z",
        "last_seen_at": "2025-11-18T11:34:41.000Z"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "seo.domains.backlinks.list",
    "platform": "seo",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0775",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other SEO Keywords & Backlinks endpoints

- [Keywords a website ranks for](https://feedmcp.com/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.1008
- [Top pages of a website](https://feedmcp.com/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0698
- [Organic competitors of a website](https://feedmcp.com/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0465
- [Keyword gap with a competitor](https://feedmcp.com/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0543
- [Referring domains of a website](https://feedmcp.com/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.062
- [Anchor text of a website](https://feedmcp.com/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.062
- [Keyword volume and difficulty in bulk](https://feedmcp.com/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0698
- [Long-tail keyword suggestions](https://feedmcp.com/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0698
- [AI prompt volume](https://feedmcp.com/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0558

## Questions

### How much does the Backlinks in detail endpoint cost?

$0.0775 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

For a website pass its main domain, such as nike.com, not a subdomain; for keywords pass the keywords, with country to pick the country.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `seo.domains.backlinks.list`.

---

HTML version: https://feedmcp.com/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/seo/domains/backlinks/list/](https://feedmcp.com/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
