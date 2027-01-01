---
title: "Ahrefs backlinks API: $0.0233 a call | FeedMCP"
description: "The top 20 links to a website: source page and title, target page, anchor text and the Domain Rating (DR) of the source site. $0.0233 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/ahrefs/domains/backlinks/list/"
---
[Data APIs](../../../../apis.md) / [Ahrefs](../../../ahrefs.md)


# Ahrefs backlinks API

The top 20 links to a website: source page and title, target page, anchor text and the Domain Rating (DR) of the source site.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/ahrefs/domains/backlinks/list` |
| ID | `ahrefs.domains.backlinks.list` |
| Price | **$0.0233** / call |
| Returns | A page of Backlink objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> The top 20 only, with no further pages; sources with a high DR usually come first. For more links, dofollow or not and when they were seen, use `seo.domains.backlinks.list`. A lookup that finds no data is still charged.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `domain` | string | yes | Domain of the website, such as nike.com; a link from the site works too. Subdomains are measured on their own; a leading www. is dropped |

## Returned fields

`data.items` is a list of Backlink objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `source_url / source_title` | string / string \| null | The page the link is on, and its title |
| `source_domain` | string \| null | Domain of the source |
| `target_url` | string \| null | The page it points to |
| `anchor` | string \| null | Anchor text; usually null for image links |
| `platform` | string | Where the data comes from: ahrefs or seo |
| `domain_rating` | number \| null | Domain Rating (DR) of the source site, 0–100 |

## When you are charged

$0.0233 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=ahrefs.domains.backlinks.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/ahrefs/domains/backlinks/list?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/ahrefs/domains/backlinks/list",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/ahrefs/domains/backlinks/list?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "ahrefs.domains.backlinks.list",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.0233"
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
        "platform": "ahrefs",
        "source_url": "https://www.example.org/gear-guide",
        "source_title": "Gear guide",
        "source_domain": "example.org",
        "target_url": "https://example.com/",
        "anchor": "Example Outdoor",
        "domain_rating": 80
      },
      {
        "platform": "ahrefs",
        "source_url": "https://www.example.net/gear-guide",
        "source_title": "Gear guide",
        "source_domain": "example.net",
        "target_url": "https://example.com/",
        "anchor": "Example Outdoor",
        "domain_rating": 70
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "ahrefs.domains.backlinks.list",
    "platform": "ahrefs",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0233",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Ahrefs endpoints

- [Ahrefs website overview](https://feedmcp.com/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0116
- [Ahrefs keyword difficulty](https://feedmcp.com/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0124
- [Ahrefs keyword ideas](https://feedmcp.com/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0086

## Questions

### How much does the Ahrefs backlinks endpoint cost?

$0.0233 per completed lookup, including one that finds no data (the lookup itself has a cost). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

For a website pass its domain, such as nike.com; for a keyword pass the keyword, with country to pick the country.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `ahrefs.domains.backlinks.list`.

---

HTML version: https://feedmcp.com/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/ahrefs/domains/backlinks/list/](https://feedmcp.com/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
