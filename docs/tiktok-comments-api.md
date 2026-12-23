---
title: "TikTok Comments API (2026): Export Video Comments and Replies to CSV, Up to 50 a Page, $0.003 a Page | FeedMCP"
description: "Export the comments on any public TikTok video, up to 50 a page, and the replies under each comment: $0.003 a page, no TikTok login, cookies or browser automation. JSON ready for CSV, ChatGPT or Claude. REST API and hosted MCP."
canonical: "https://feedmcp.com/tiktok-comments-api/"
---
[Data APIs](./apis.md) / [TikTok](./apis/tiktok.md)


# TikTok Comments API: Comments and Replies

Self-hosted TikTok comment scrapers need request signing, proxies and constant fixes. FeedMCP reads the comments on **any public TikTok video**, **up to 50 a page**, and the **replies under each comment**, for **$0.003 a page**. About 1,000 comments cost **$0.06**.

| Check | FeedMCP |
| --- | --- |
| Login & accounts | Public data only: no TikTok login, cookies or browser automation, and calls never touch your account. See [public-data compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site). |
| Commercial use | Allowed for SaaS products, analytics pipelines and AI agents under the [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) and [Acceptable Use Policy](https://feedmcp.com/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site). |
| Live status | Success rates from real calls for every endpoint on the [status page](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site), refreshed every 10 minutes; JSON at `GET https://api.feedmcp.com/v1/catalog/status` (no key needed). |
| Billing | Pay per call, no monthly fee. Failed, timed-out and not-found calls cost $0.00. `X-Max-Price` caps one call, each key can have a spend cap, and `Idempotency-Key` retries within 24 hours are charged once. |
| Interfaces | REST API with an [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json), hosted MCP server `https://api.feedmcp.com/mcp` (OAuth 2.1 or API key), Python `feedmcp-sdk` and TypeScript `feedmcp`. |
| Free trial | $0.10 credit on sign-up, no card required. |

## Endpoints and prices

| Endpoint | Request | Price | What it returns |
| --- | --- | --- | --- |
| [TikTok video comments](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/tiktok/videos/comments/list` | $0.003 a page | Comments under a video: text, time, commenter, likes and reply count; `limit` up to 50 |
| [TikTok comment replies](https://feedmcp.com/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/tiktok/videos/comments/replies/list` | $0.003 a page | Replies under one comment (comment `id` plus the video ID as `post_id`) |
| [TikTok video](https://feedmcp.com/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/tiktok/videos/get` | $0.003 a call | Views, likes, comment count, shares and saves of the video |
| [TikTok video search](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/tiktok/videos/search` | $0.003 a page | Find videos by keyword and region to collect comments from |

Prices come from the live catalog (2026-12-23).

## What you can build

- Product research: what buyers praise and complain about under viral videos
- Brand and campaign sentiment tracking
- Comment datasets for LLM analysis, classification and reporting
- Creator vetting: real engagement versus generic comments

## How it works

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) ($0.10 free credit, no card) and create an API key.
2. Call `GET /v1/tiktok/videos/comments/list?id=VIDEO_ID&limit=50` (the video ID is the number after /video/ in the link) and follow `page.next_cursor`.
3. For comments with `reply_count > 0`, call `GET /v1/tiktok/videos/comments/replies/list` with the comment `id` and the video ID as `post_id`.

## Returned fields

| Field | Type | Meaning |
| --- | --- | --- |
| `id` | `string` | Comment ID |
| `text` | `string \| null` | Comment text |
| `created_at` | `string \| null` | Posted at, ISO 8601, UTC |
| `author.id` | `string \| null` | Commenter ID (none for WeChat comments) |
| `author.name` | `string \| null` | Commenter name |
| `likes` | `number \| null` | Likes (score on Reddit, reactions on Facebook) |
| `reply_count` | `number \| null` | Replies |

## Request examples

### cURL

```bash
curl "https://api.feedmcp.com/v1/tiktok/videos/comments/list?id=7700200904678559006&limit=50" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import csv, os, requests

API = "https://api.feedmcp.com"
HEADERS = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def get(path, **params):
    params = {k: v for k, v in params.items() if v is not None}
    r = requests.get(API + path, params=params, headers=HEADERS, timeout=60)
    if r.status_code == 404:  # not found / nothing to return: not charged
        return None
    r.raise_for_status()
    return r.json()

def pages(path, max_pages=10, **params):
    """Follow page.next_cursor; each page is billed on its own."""
    cursor = None
    for _ in range(max_pages):
        body = get(path, cursor=cursor, **params)
        if body is None:
            return
        yield from body["data"]["items"]
        cursor = (body.get("page") or {}).get("next_cursor")
        if not cursor:
            return

VIDEO_ID = "7700200904678559006"  # tiktok.com/@user/video/7700200904678559006

with open("tiktok_comments.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["level", "id", "author", "text", "likes", "replies", "created_at"])
    for c in pages("/v1/tiktok/videos/comments/list", max_pages=20, id=VIDEO_ID, limit=50):
        w.writerow(["comment", c["id"], (c.get("author") or {}).get("name"), c["text"], c["likes"], c["reply_count"], c["created_at"]])
        if c.get("reply_count"):
            for r in pages("/v1/tiktok/videos/comments/replies/list", max_pages=2, id=c["id"], post_id=VIDEO_ID):
                w.writerow(["reply", r["id"], (r.get("author") or {}).get("name"), r["text"], r["likes"], "", r["created_at"]])
```

### Claude, ChatGPT, Cursor (MCP)

Add `https://api.feedmcp.com/mcp` as a remote MCP server ([setup](https://feedmcp.com/mcp/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)), then ask:

> Read the comments and replies on https://www.tiktok.com/@sophiaquiz.de/video/7700200904678559006 and list the top questions viewers ask.

## What it costs

| Job | Calls | Cost |
| --- | --- | --- |
| One page (up to 50 comments) | 1 call | $0.003 |
| About 1,000 comments | 20 pages | $0.06 |
| About 10,000 comments | 200 pages | $0.60 |

Failed calls are free. Each response’s `meta.billing` shows the exact charge.

## Questions

### Do I need a TikTok account or cookies to scrape comments?

No. Comments are read from public videos without any TikTok login, cookie or browser automation, so nothing expires and no account can be banned.

### Are comment replies included?

Yes. Each comment has `reply_count`; pass the comment `id` and the video ID (`post_id`) to `/v1/tiktok/videos/comments/replies/list` to page through its replies.

### How many comments per request?

Up to 50 a page with `limit=50` (default 20). Each page is billed once, whatever the page size.

### How much does it cost to export 10,000 TikTok comments?

About 200 pages at $0.003, so $0.60. Failed calls are free and there is no monthly fee.

### Where do I find the video ID?

It is the long number after /video/ in a tiktok.com link, and the `id` field in search and account video results.

### Can I export TikTok comments to CSV?

Yes. The Python example above writes comments and replies to a UTF-8 CSV that opens in Excel or Google Sheets.

### Can Claude or ChatGPT read TikTok comments directly?

Yes. Connect the hosted MCP server `https://api.feedmcp.com/mcp`; see the [TikTok MCP server](https://feedmcp.com/mcp/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

## Related

- [TikTok comments endpoint reference](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [TikTok comment replies endpoint reference](https://feedmcp.com/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [TikTok Search API: videos, creators and trending searches](https://feedmcp.com/tiktok-search-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [All TikTok endpoints and prices](https://feedmcp.com/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Export TikTok comments to CSV for product research](https://feedmcp.com/answers/export-tiktok-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [TikTok Shop products and buyer reviews](https://feedmcp.com/answers/export-tiktok-shop-products-and-reviews/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)

---

HTML version: https://feedmcp.com/tiktok-comments-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site
