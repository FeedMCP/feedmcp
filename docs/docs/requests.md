---
title: "Requests and responses | FeedMCP docs"
description: "The response envelope, pagination and view=full."
canonical: "https://feedmcp.com/docs/requests/"
---
[Docs](../docs.md)


# Requests and responses

## Requests

An endpoint ID with dots turned into slashes is its path: `douyin.videos.comments.list` is `GET /v1/douyin/videos/comments/list`. Parameters go in the query string, or POST them as JSON.

## Responses

Every endpoint answers in the same envelope:

```json
{
  "code": "ok",
  "request_id": "req_…",
  "data": {
    "items": [
      "…"
    ]
  },
  "page": {
    "next_cursor": "…",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "douyin.videos.comments.list",
    "platform": "douyin",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "billing": {
      "charged": true,
      "amount": "0.003",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

| Field | Meaning |
| --- | --- |
| `data.item` / `data.items` | item for single objects, items for lists |
| `page.next_cursor` | Cursor for the next page; null when there is none |
| `meta.billing` | What this call cost and the balance left (USD) |
| `meta.fetched_at` | When the platform was read |
| `warnings` | Notes such as "No results" |
| `request_id` | This call's ID, for support and lookups |

## Pagination

When a list has `page.next_cursor`, pass it back unchanged as `cursor` with the same other parameters. Each page is billed. Use the same endpoint and API key. Restart from the first page if an older cursor is rejected.

## Answers that take a while

The [AI answer endpoints](https://feedmcp.com/apis/ai_answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs) wait for the AI to finish, which can take more than 45 seconds. In that case you first get `data.item.status: "processing"` and a `task_id`, free of charge; call the same endpoint again 20 seconds later with only `task_id`. It is valid for 24 hours and one answer is charged once. The [web page speed test](https://feedmcp.com/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs) works the same way.

## view=full

Use `view=full` to include reviewed platform business fields as `raw`. It is an object for a single result, an array for a list, or `null` when there are no reviewed fields for the endpoint or response. Standard data and pricing still apply. Use `page.next_cursor` for pagination.

## Look up a call

```bash
curl "https://api.feedmcp.com/v1/calls/req_…" -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

---

HTML version: https://feedmcp.com/docs/requests/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs

---

> Live page: [https://feedmcp.com/docs/requests/](https://feedmcp.com/docs/requests/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)
