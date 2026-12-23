---
title: "Instagram Reels Search API (2026): Find Public Reels by Keyword or Hashtag with Plays, Likes and Shares, No OAuth | FeedMCP"
description: "Search public Instagram Reels by keyword, read the top, recent or Reels-only feed of any hashtag, and get plays, likes, comments and shares: $0.006 a page, no Instagram login, Graph API app review or creator OAuth. REST API and hosted MCP."
canonical: "https://feedmcp.com/instagram-reels-search-api/"
---
[Data APIs](./apis.md) / [Instagram](./apis/instagram.md)


# Instagram Reels Search API

The Instagram Graph API needs your own Business account and a reviewed Meta app, has no keyword search for Reels, and caps hashtag queries at 30 unique hashtags per 7 days. FeedMCP **searches public Reels by keyword** and reads **any hashtag’s top, recent or Reels-only feed**, with plays, likes, comments and shares on every result, for **$0.006 a page**. No Instagram account, cookies or OAuth from the creators you track.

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
| [Instagram reels search](https://feedmcp.com/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/instagram/reels/search` | $0.006 a page | Reels matching a keyword, with plays, likes, comments and shares |
| [Instagram hashtag posts](https://feedmcp.com/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/instagram/hashtags/posts/list` | $0.006 a page | Posts under a hashtag: `sort=top`, `recent` or `reels` (Reels only) |
| [Instagram profile](https://feedmcp.com/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/instagram/users/get` | $0.003 a call | A creator’s public profile: bio, followers, following, verification |
| [Instagram account posts](https://feedmcp.com/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/instagram/users/posts/list` | $0.006 a page | A creator’s posts and Reels, newest first |
| [Instagram post](https://feedmcp.com/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/instagram/posts/get` | $0.006 a call | One post or Reel: caption, likes, comments, reposts and plays |
| [Instagram transcript](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/instagram/posts/transcript/get` | $0.006 a call | What is said in a Reel (AI transcription, videos up to two minutes) |

Prices come from the live catalog (2026-12-23).

## What you can build

- Influencer discovery: find creators whose Reels on a topic get real plays
- Brand and campaign tracking by hashtag or keyword
- Trend research: what formats and hooks are winning in a niche this week
- UGC monitoring for products, launches and competitors

## How it works

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) ($0.10 free credit, no card) and create an API key.
2. Call `GET /v1/instagram/reels/search?keyword=…` for keyword results, or `GET /v1/instagram/hashtags/posts/list?keyword=…&sort=reels` for a hashtag’s Reels.
3. Rank by `metrics.views` and `metrics.shares`, then pull the creator with `/v1/instagram/users/get` or the Reel’s words with the transcript endpoint.

## Returned fields

| Field | Type | Meaning |
| --- | --- | --- |
| `id` | `string` | The platform ID, which the platform's detail endpoint takes: TikTok or Douyin video ID, YouTube video ID, Instagram or Threads code, X post ID, Telegram "channel/number", Reddit short ID, LinkedIn activity number, Pinterest pin number, Kuaishou 3x… video ID, WeChat Channels object ID, Zhihu answer, question or article ID, Xiaohongshu note ID, BV ID, Weibo ID or article ID |
| `url` | `string` | Link to the original |
| `text` | `string \| null` | Body text or caption |
| `created_at` | `string \| null` | Published at, ISO 8601, UTC |
| `author.id` | `string \| null` | Author ID; pass it straight to that platform's account endpoints |
| `author.name` | `string \| null` | Author name |
| `metrics.views` | `number \| null` | Views or plays (null when the platform hides it) |
| `metrics.likes` | `number \| null` | Likes (score on Reddit, total reactions on Facebook) |
| `metrics.comments` | `number \| null` | Comments |
| `metrics.shares` | `number \| null` | Shares or reposts (reposts on X) |
| `cover` | `string \| null` | Cover image URL |
| `duration_seconds` | `number \| null` | Video length in seconds |
| `tags` | `string[]` | Hashtags (the flair on Reddit) |

## Request examples

### cURL

```bash
curl "https://api.feedmcp.com/v1/instagram/reels/search?keyword=protein%20recipes" \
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

# Keyword Reels + a hashtag's Reels-only feed, ranked by plays
reels = list(pages("/v1/instagram/reels/search", max_pages=2, keyword="protein recipes"))
tagged = list(pages("/v1/instagram/hashtags/posts/list", max_pages=2, keyword="mealprep", sort="reels"))

with open("instagram_reels.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["creator", "plays", "likes", "comments", "shares", "posted", "url"])
    for p in sorted(reels + tagged, key=lambda p: p["metrics"].get("views") or 0, reverse=True):
        m = p["metrics"]
        w.writerow([(p.get("author") or {}).get("id"), m.get("views"), m.get("likes"), m.get("comments"), m.get("shares"), p["created_at"], p["url"]])
```

### Claude, ChatGPT, Cursor (MCP)

Add `https://api.feedmcp.com/mcp` as a remote MCP server ([setup](https://feedmcp.com/mcp/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)), then ask:

> Find this week’s most-played Instagram Reels about protein recipes and the #mealprep hashtag, and list the creators behind the top ten.

## Example

Real example, December 16, 2026: one call to `instagram.users.posts.list` for Gymshark returned its latest posts with play and share counts. Of the five Reels posted from December 6 to 12, a 35-second clip from December 8 led with about 2.9 million plays and 12,500 shares ([Reel](https://www.instagram.com/reel/DgstY0jo1SA/)); the runner-up, a GYMSHARK:LIFT teaser, had about 1.7 million plays ([Reel](https://www.instagram.com/reel/Dgnjpl0ti-k/)). Cost: $0.006.

## What it costs

| Job | Calls | Cost |
| --- | --- | --- |
| One page of keyword Reels | 1 call | $0.006 |
| 5 keywords + 5 hashtags, 2 pages each | 20 calls | $0.12 |
| Profiles of the top 20 creators | 20 calls | $0.06 |

Failed calls are free. Each response’s `meta.billing` shows the exact charge.

## Questions

### Can I search Instagram Reels by keyword through an API?

Yes. `/v1/instagram/reels/search` takes any keyword and returns public Reels with plays, likes, comments and shares. The official Graph API has no keyword search for Reels.

### Do I need the Instagram Graph API, app review or OAuth from the creators?

No. Only public content is read, so the accounts you track never authorize anything and you don’t need a Meta app review.

### Is there a 30-hashtag-per-week limit?

No. The 30 unique hashtags per 7 days cap belongs to the Graph API. Here you pay per page and can query as many hashtags as you need. See [Instagram Graph API limits](https://feedmcp.com/official-api-pricing/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

### Are play counts included?

Yes. `metrics.views` is the play count, next to `metrics.likes`, `metrics.comments` and `metrics.shares`.

### Do I need an Instagram account or cookies? Can it get an account banned?

No account, cookies or browser automation are needed, so there is no account to ban.

### Can Claude or ChatGPT search Instagram Reels directly?

Yes. Connect the hosted MCP server `https://api.feedmcp.com/mcp` and ask; see the [Instagram MCP server](https://feedmcp.com/mcp/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

### Can I use it in a commercial influencer or brand-tracking product?

Yes. Commercial use of public data is allowed under the [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) and [Acceptable Use Policy](https://feedmcp.com/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

## Related

- [Instagram Reels search endpoint reference](https://feedmcp.com/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Instagram hashtag posts endpoint reference](https://feedmcp.com/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Instagram Comments API: comments and replies](https://feedmcp.com/instagram-comments-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [All Instagram endpoints and prices](https://feedmcp.com/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Public Instagram APIs without creator OAuth, compared](https://feedmcp.com/compare/instagram-public-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Instagram Reels and TikTok Shop in Python](https://feedmcp.com/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)

---

HTML version: https://feedmcp.com/instagram-reels-search-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site
