---
title: "Web page speed test API: $0.0155 a call | FeedMCP"
description: "Test a web page live with Google Lighthouse: scores for performance, accessibility, best practices and SEO, load timings such as LCP, CLS and TBT, page weight, and the audits it fails. Mobile or desktop, usually a little over a minute. $0.0155 per finished test; collecting the same result again with `task_id` is free. Tests still running, pages that cannot be opened, bad parameters and timeouts are free."
canonical: "https://feedmcp.com/apis/web/pages/speed/get/"
---
[Data APIs](../../../../apis.md) / [Web Page Checks](../../../web.md)


# Web page speed test API

Test a web page live with Google Lighthouse: scores for performance, accessibility, best practices and SEO, load timings such as LCP, CLS and TBT, page weight, and the audits it fails. Mobile or desktop, usually a little over a minute.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/web/pages/speed/get` |
| ID | `web.pages.speed.get` |
| Price | **$0.0155** / call |
| Returns | One Page speed object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> The page is opened and measured live, usually in a little over a minute; set a 60-second timeout. If it is not done within 45 seconds you get `status: "processing"` and a `task_id`, free of charge; call again 20 seconds later with only `task_id`, and repeat until it is done. Results vary a little between runs; test a few times and take the middle value. The test opens the page from outside mainland China, so sites hosted there look slower. A page that cannot be opened is free.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `url` | string | <span class="nw">one of</span> | Full address of the page. It has to be public: no IP addresses, ports or pages behind a login |
| `device` | `mobile` / `desktop` | no | Test as a phone (mobile) or a computer (desktop); default `mobile` |
| `task_id` | string | <span class="nw">one of</span> | The task_id from a test that was still running: collects the result without testing again. Valid for 24 hours; each test is charged once |

## Returned fields

`data.item` is one Page speed object, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `status` | string | completed, or processing: still running and not charged yet; call again later with only task_id |
| `task_id` | string | Collects this result, valid for 24 hours. Collecting a result you already paid for is free |
| `retry_after_seconds` | number | Only when processing: how many seconds to wait before collecting |
| `id` | string | The address that finally opened |
| `platform` | string | Always web |
| `url / final_url` | string | The address you passed and the one it ended on |
| `device` | string | mobile or desktop |
| `tested_at` | string \| null | When it was tested, ISO 8601, UTC |
| `scores` | object | Scores from 0 to 100: performance, accessibility, best_practices and seo |
| `lab` | object | Timings in milliseconds: fcp_ms, lcp_ms, tbt_ms, speed_index_ms, interactive_ms and server_response_ms; cls measures layout shift, lower is better |
| `page_bytes` | number \| null | Total bytes the page downloads |
| `issues` | object[] | Audits the page fails, performance first: id, category (performance, accessibility, best_practices or seo), title, detail and score (0–100) |

## When you are charged

$0.0155 per finished test; collecting the same result again with `task_id` is free. Tests still running, pages that cannot be opened, bad parameters and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=web.pages.speed.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/web/pages/speed/get?url=https%3A%2F%2Fwww.example.com%2F" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/web/pages/speed/get",
    params={"url": "https://www.example.com/"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/web/pages/speed/get?url=https%3A%2F%2Fwww.example.com%2F", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "web.pages.speed.get",
  "params": {
    "url": "https://www.example.com/"
  },
  "max_price": "0.0155"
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
      "platform": "web",
      "status": "completed",
      "task_id": "",
      "id": "https://www.example.com/",
      "url": "https://www.example.com/",
      "final_url": "https://www.example.com/",
      "device": "mobile",
      "tested_at": "2025-11-18T21:06:40.000Z",
      "scores": {
        "performance": 72,
        "accessibility": 95,
        "best_practices": 96,
        "seo": 100
      },
      "lab": {
        "fcp_ms": 1800,
        "lcp_ms": 3100,
        "tbt_ms": 220,
        "cls": 0.02,
        "speed_index_ms": 3600,
        "interactive_ms": 4200,
        "server_response_ms": 90
      },
      "page_bytes": 1850000,
      "issues": [
        {
          "id": "unused-javascript",
          "category": "performance",
          "title": "Reduce unused JavaScript",
          "detail": "Est savings of 180 KiB",
          "score": 50
        },
        {
          "id": "color-contrast",
          "category": "accessibility",
          "title": "Background and foreground colors do not have a sufficient contrast ratio.",
          "detail": null,
          "score": 0
        }
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "web.pages.speed.get",
    "platform": "web",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0155",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Web Page Checks endpoints

- [Web page SEO audit](https://feedmcp.com/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003

## Questions

### How much does the Web page speed test endpoint cost?

$0.0155 per finished test; collecting the same result again with `task_id` is free. Tests still running, pages that cannot be opened, bad parameters and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

Pass the full address of a page, such as https://www.example.com/blog.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `web.pages.speed.get`.

---

HTML version: https://feedmcp.com/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/web/pages/speed/get/](https://feedmcp.com/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
