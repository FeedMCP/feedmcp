---
title: "Instagram Comments API (2026): Scrape Comments and Replies from Public Posts and Reels, No Login, $0.006 a Page | FeedMCP"
description: "Pull the comments on any public Instagram post or Reel, newest or most popular first, and the replies under each comment: $0.006 a page, no Instagram login, cookies or Graph API access to the account. REST API and hosted MCP."
canonical: "https://feedmcp.com/instagram-comments-api/"
---
[Data APIs](./apis.md) / [Instagram](./apis/instagram.md)


# Instagram Comments API: Comments and Replies

With the Instagram Graph API you can read comment text only on media owned by the account that authorized your app. FeedMCP reads the comments on **any public post or Reel** by link or shortcode, newest or most popular first, and the **replies under each comment**, for **$0.006 a page**. No Instagram account, cookies or browser automation.

| Check | FeedMCP |
| --- | --- |
| Login & accounts | Public data only: no Instagram login, cookies or browser automation, and calls never touch your account. See [public-data compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site). |
| Commercial use | Allowed for SaaS products, analytics pipelines and AI agents under the [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) and [Acceptable Use Policy](https://feedmcp.com/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site). |
| Live status | Success rates from real calls for every endpoint on the [status page](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site), refreshed every 10 minutes; JSON at `GET https://api.feedmcp.com/v1/catalog/status` (no key needed). |
| Billing | Pay per call, no monthly fee. Failed, timed-out and not-found calls cost $0.00. `X-Max-Price` caps one call, each key can have a spend cap, and `Idempotency-Key` retries within 24 hours are charged once. |
| Interfaces | REST API with an [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json), hosted MCP server `https://api.feedmcp.com/mcp` (OAuth 2.1 or API key), Python `feedmcp-sdk` and TypeScript `feedmcp`. |
| Free trial | $0.10 credit on sign-up, no card required. |

## Endpoints and prices

| Endpoint | Request | Price | What it returns |
| --- | --- | --- | --- |
| [Instagram post comments](https://feedmcp.com/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/instagram/posts/comments/list` | $0.006 a page | Comments under a post or Reel, `sort=recent` or `popular`, by link or shortcode |
| [Instagram comment replies](https://feedmcp.com/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/instagram/posts/comments/replies/list` | $0.006 a page | Replies under one comment (comment `id` plus the post shortcode) |
| [Instagram post](https://feedmcp.com/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/instagram/posts/get` | $0.006 a call | Caption, likes, comment count and plays of the post |
| [Instagram account posts](https://feedmcp.com/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/instagram/users/posts/list` | $0.006 a page | An account’s latest posts and Reels, to collect comments across a profile |

Prices come from the live catalog (2026-12-16).

## What you can build

- Comment exports for brand, competitor and influencer posts
- Sentiment and purchase-intent analysis on product launches
- Giveaway and campaign audits that need every commenter
- Customer feedback datasets for ChatGPT, Claude or your own model

## How it works

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) ($0.10 free credit, no card) and create an API key.
2. Call `GET /v1/instagram/posts/comments/list` with `url` (post or Reel link) or `id` (the shortcode after /p/ or /reel/) and follow `page.next_cursor`.
3. For comments with `reply_count > 0`, call `GET /v1/instagram/posts/comments/replies/list` with the comment `id` and the post shortcode as `post_id`.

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
curl -G "https://api.feedmcp.com/v1/instagram/posts/comments/list" \
  --data-urlencode "url=https://www.instagram.com/reel/DgstY0jo1SA/" \
  -d sort=popular \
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

SHORTCODE = "DgstY0jo1SA"  # instagram.com/reel/DgstY0jo1SA/

with open("instagram_comments.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["level", "id", "author", "text", "likes", "replies", "created_at"])
    for c in pages("/v1/instagram/posts/comments/list", max_pages=10, id=SHORTCODE, sort="popular"):
        w.writerow(["comment", c["id"], (c.get("author") or {}).get("name"), c["text"], c["likes"], c["reply_count"], c["created_at"]])
        if c.get("reply_count"):
            for r in pages("/v1/instagram/posts/comments/replies/list", max_pages=2, id=c["id"], post_id=SHORTCODE):
                w.writerow(["reply", r["id"], (r.get("author") or {}).get("name"), r["text"], r["likes"], "", r["created_at"]])
```

### Claude, ChatGPT, Cursor (MCP)

Add `https://api.feedmcp.com/mcp` as a remote MCP server ([setup](https://feedmcp.com/mcp/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)), then ask:

> Read the most popular comments and replies on https://www.instagram.com/reel/DgstY0jo1SA/ and summarize what people ask about.

## What it costs

| Job | Calls | Cost |
| --- | --- | --- |
| One page of comments | 1 call | $0.006 |
| 10 pages of comments on one Reel | 10 calls | $0.06 |
| Comments on an account’s latest 12 posts, 3 pages each | 1 posts page + 36 comment pages | about $0.222 |

Failed calls are free. Each response’s `meta.billing` shows the exact charge.

## Questions

### Can I get comments from Instagram posts I don’t own?

Yes. Any public post or Reel works by link or shortcode. The account doesn’t need to authorize your app and you don’t need a Business account.

### Are comment replies included?

Yes. Every comment has `reply_count`; call `/v1/instagram/posts/comments/replies/list` with the comment `id` and the post shortcode to page through its replies.

### Do I need an Instagram login or cookies?

No. Nothing runs through an Instagram account, so there is no session to expire and no account to get banned.

### How much does it cost?

$0.006 a page of comments and $0.006 a page of replies, no monthly fee. Failed calls are free, and `X-Max-Price` caps what one call can cost.

### Can I sort comments by popularity?

Yes. `sort=popular` returns the most-liked comments first; `sort=recent` (the default) returns the newest first.

### Can Claude or ChatGPT read Instagram comments directly?

Yes. Connect the hosted MCP server `https://api.feedmcp.com/mcp`; see the [Instagram MCP server](https://feedmcp.com/mcp/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

## Related

- [Instagram comments endpoint reference](https://feedmcp.com/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Instagram comment replies endpoint reference](https://feedmcp.com/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Instagram Reels Search API](https://feedmcp.com/instagram-reels-search-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [All Instagram endpoints and prices](https://feedmcp.com/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Export posts and comments from a public Instagram account](https://feedmcp.com/answers/export-instagram-posts-and-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Instagram requires login: how to fetch public posts and Reels](https://feedmcp.com/answers/instagram-login-required-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)

---

HTML version: https://feedmcp.com/instagram-comments-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site
