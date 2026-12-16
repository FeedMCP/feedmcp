---
title: "YouTube Comments API (2026): Export All Comments and Nested Replies to CSV, No Quota, $0.003 a Page | FeedMCP"
description: "Page through every public comment on a YouTube video, top or newest first, and pull the nested replies under each one: $0.003 a page, no YouTube Data API quota or OAuth, JSON that drops straight into CSV. REST API and hosted MCP."
canonical: "https://feedmcp.com/youtube-comments-api/"
---
[Data APIs](./apis.md) / [YouTube](./apis/youtube.md)


# YouTube Comments API: Comments and Nested Replies

The official YouTube Data API charges quota units for every request and gives a default project 10,000 units a day. FeedMCP pages through a video’s public comments (`sort=top` or `newest`) and fetches the **full reply thread** under any comment with its `replies_token`, for **$0.003 a page**. No Google Cloud project, no quota, no YouTube login.

| Check | FeedMCP |
| --- | --- |
| Login & accounts | Public data only: no YouTube login, cookies or browser automation, and calls never touch your account. See [public-data compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site). |
| Commercial use | Allowed for SaaS products, analytics pipelines and AI agents under the [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) and [Acceptable Use Policy](https://feedmcp.com/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site). |
| Live status | Success rates from real calls for every endpoint on the [status page](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site), refreshed every 10 minutes; JSON at `GET https://api.feedmcp.com/v1/catalog/status` (no key needed). |
| Billing | Pay per call, no monthly fee. Failed, timed-out and not-found calls cost $0.00. `X-Max-Price` caps one call, each key can have a spend cap, and `Idempotency-Key` retries within 24 hours are charged once. |
| Interfaces | REST API with an [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json), hosted MCP server `https://api.feedmcp.com/mcp` (OAuth 2.1 or API key), Python `feedmcp-sdk` and TypeScript `feedmcp`. |
| Free trial | $0.10 credit on sign-up, no card required. |

## Endpoints and prices

| Endpoint | Request | Price | What it returns |
| --- | --- | --- | --- |
| [YouTube video comments](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/youtube/videos/comments/list` | $0.003 a page | Top-level comments of a video, `sort=top` or `newest`, page by page |
| [YouTube comment replies](https://feedmcp.com/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/youtube/videos/comments/replies/list` | $0.003 a page | The replies under one comment, using the comment’s `replies_token` |
| [YouTube video](https://feedmcp.com/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/youtube/videos/get` | $0.003 a call | Views, likes and comment count, to estimate pages before you export |
| [YouTube video search](https://feedmcp.com/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/youtube/videos/search` | $0.003 a page | Find videos by keyword, upload window, country and language |

Prices come from the live catalog (2026-12-16).

## What you can build

- Audience research and product feedback mining across competitor videos
- Sentiment and topic dashboards for brand and creator campaigns
- Comment datasets for LLM summarization, classification or fine-tuning
- Moderation and community tools that need whole reply threads, not just top-level comments

## How it works

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) ($0.10 free credit, no card) and create an API key.
2. Call `GET /v1/youtube/videos/comments/list` with the video `id` and follow `page.next_cursor` until you have enough pages.
3. For each comment with `reply_count > 0`, pass its `replies_token` to `GET /v1/youtube/videos/comments/replies/list`.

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
| `replies_token` | `string \| null` | Token for this comment’s replies (YouTube only; pass it to the replies endpoint) |

## Good to know

- Replies are fetched with the comment’s `replies_token` from the comment list, not with the comment ID.
- YouTube shows comment times as labels like “11 hours ago”; `created_at` is converted from that label, so it is approximate.

## Request examples

### cURL

```bash
curl "https://api.feedmcp.com/v1/youtube/videos/comments/list?id=x0nzap53Nnw&sort=top" \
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

# Export comments and their nested replies to CSV
with open("youtube_comments.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["level", "id", "author", "text", "likes", "replies", "created_at"])
    for c in pages("/v1/youtube/videos/comments/list", max_pages=10, id="x0nzap53Nnw", sort="top"):
        w.writerow(["comment", c["id"], (c.get("author") or {}).get("name"), c["text"], c["likes"], c["reply_count"], c["created_at"]])
        if c.get("replies_token"):
            for r in pages("/v1/youtube/videos/comments/replies/list", max_pages=3, token=c["replies_token"]):
                w.writerow(["reply", r["id"], (r.get("author") or {}).get("name"), r["text"], r["likes"], "", r["created_at"]])
```

### Claude, ChatGPT, Cursor (MCP)

Add `https://api.feedmcp.com/mcp` as a remote MCP server ([setup](https://feedmcp.com/mcp/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)), then ask:

> Read the top comments and their replies on https://www.youtube.com/watch?v=x0nzap53Nnw and group the complaints by theme.

## What it costs

| Job | Calls | Cost |
| --- | --- | --- |
| One page of comments | 1 call | $0.003 |
| About 1,000 top-level comments (about 20 a page) | 50 pages | about $0.15 |
| Plus replies for 100 comments | 100 reply pages | about $0.30 |

Failed calls are free. Each response’s `meta.billing` shows the exact charge.

## Questions

### Does it return nested replies, not just top-level comments?

Yes. Every comment with replies carries a `replies_token`; pass it to `/v1/youtube/videos/comments/replies/list` to page through the whole thread.

### Do I need a YouTube Data API key or quota?

No. There is no Google Cloud project or daily quota. You pay per page and can export as many comments as you need.

### How much does it cost to export 10,000 comments?

About 500 pages at $0.003, so roughly $1.50, plus $0.003 per reply page if you want replies. Failed calls are free.

### Can I sort by newest?

Yes. Pass `sort=newest` to get the latest comments first, or `sort=top` (the default) for YouTube’s top comments.

### Can I export to CSV or Excel?

The API returns JSON with the same fields on every page; the Python example above writes a UTF-8 CSV that opens cleanly in Excel and Google Sheets.

### Can Claude or ChatGPT analyze YouTube comments directly?

Yes. Connect the hosted MCP server `https://api.feedmcp.com/mcp` and ask in plain language; the assistant pages through comments and replies itself. See the [YouTube MCP server](https://feedmcp.com/mcp/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

### Can this get my YouTube account banned?

No. Calls never use your Google or YouTube account.

## Related

- [YouTube comments endpoint reference](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [YouTube comment replies endpoint reference](https://feedmcp.com/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [YouTube Transcript API](https://feedmcp.com/youtube-transcript-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [All YouTube endpoints and prices](https://feedmcp.com/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Batch-export a channel’s comments and transcripts](https://feedmcp.com/answers/export-youtube-comments-and-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Mine product pain points from comments with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)

---

HTML version: https://feedmcp.com/youtube-comments-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site
