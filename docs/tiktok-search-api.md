---
title: "TikTok Search API (2026): Search Videos by Keyword and Region, Find Creators and Trending Searches, Commercial Use | FeedMCP"
description: "Search TikTok videos by keyword in any region and time window, sorted by relevance or likes, find creator accounts by keyword and read today’s trending searches: $0.003 a call, no Research API approval, commercial use allowed. REST API and hosted MCP."
canonical: "https://feedmcp.com/tiktok-search-api/"
---
[Data APIs](./apis.md) / [TikTok](./apis/tiktok.md)


# TikTok Search API for Commercial Products

TikTok’s Research API is limited to approved non-profit researchers and can’t be used in commercial products. FeedMCP **searches public TikTok videos by keyword in a region you choose** (two-letter country code) within a time window, sorted by relevance or likes, **finds creator accounts by keyword**, and lists **today’s trending searches**, for **$0.003 a call**. Self-serve, pay per call, no application.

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
| [TikTok video search](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/tiktok/videos/search` | $0.003 a page | Videos by keyword: `region` (US, GB, JP…), `time` (day to half_year), `sort` (relevance or likes) |
| [TikTok account search](https://feedmcp.com/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/tiktok/users/search` | $0.003 a page | Creator accounts by keyword, with followers, videos and likes, 20 a page |
| [TikTok trending searches](https://feedmcp.com/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/tiktok/trends/list` | $0.003 a page | Today’s trending search terms on TikTok |
| [TikTok profile](https://feedmcp.com/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/tiktok/users/get` | $0.003 a call | A creator’s profile: bio, verification, followers, likes received |
| [TikTok account videos](https://feedmcp.com/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/tiktok/users/videos/list` | $0.003 a page | A creator’s videos, newest first |
| [TikTok video](https://feedmcp.com/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/tiktok/videos/get` | $0.003 a call | One video: caption, hashtags, views, likes, comments, shares and saves |
| [TikTok transcript](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/tiktok/videos/transcript/get` | $0.006 a call | What is said in a video: TikTok captions first, AI transcription for videos up to two minutes otherwise |

Prices come from the live catalog (2026-12-16).

## What you can build

- TikTok analytics and social listening products for brands and agencies
- Creator discovery by niche, market and engagement
- Market-by-market content research: compare what wins in the US, UK and Japan
- Trend alerts from today’s trending searches

## How it works

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) ($0.10 free credit, no card) and create an API key.
2. Call `GET /v1/tiktok/videos/search?keyword=…&region=US&time=week&sort=likes` and follow `page.next_cursor` for more.
3. Use `/v1/tiktok/users/search` to find creators and `/v1/tiktok/trends/list` for today’s trending searches.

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
| `metrics.favorites` | `number \| null` | Saves (bookmarks on X, saves on Pinterest) |
| `duration_seconds` | `number \| null` | Video length in seconds |
| `tags` | `string[]` | Hashtags (the flair on Reddit) |

## Request examples

### cURL

```bash
curl "https://api.feedmcp.com/v1/tiktok/videos/search?keyword=standing%20desk&region=GB&time=week&sort=likes" \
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

# Most-liked videos this week, market by market
with open("tiktok_search.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["region", "creator", "views", "likes", "comments", "shares", "posted", "url"])
    for region in ["US", "GB", "JP"]:
        for v in pages("/v1/tiktok/videos/search", max_pages=2, keyword="standing desk", region=region, time="week", sort="likes"):
            m = v["metrics"]
            w.writerow([region, (v.get("author") or {}).get("id"), m.get("views"), m.get("likes"), m.get("comments"), m.get("shares"), v["created_at"], v["url"]])

creators = list(pages("/v1/tiktok/users/search", max_pages=1, keyword="desk setup"))
trending = list(pages("/v1/tiktok/trends/list", max_pages=1))
print([c["id"] for c in creators[:5]], [t["keyword"] for t in trending[:10]])
```

### Claude, ChatGPT, Cursor (MCP)

Add `https://api.feedmcp.com/mcp` as a remote MCP server ([setup](https://feedmcp.com/mcp/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)), then ask:

> Search TikTok for “standing desk” videos from the past week in the US and the UK, sorted by likes, and compare the top five in each market.

## What it costs

| Job | Calls | Cost |
| --- | --- | --- |
| One page of search results | 1 call | $0.003 |
| 3 keywords × 3 regions × 2 pages, daily | 18 calls a day | $0.054 a day |
| Creator search + today’s trending searches | 2 calls | $0.006 |

Failed calls are free. Each response’s `meta.billing` shows the exact charge.

## Questions

### Is there a commercial alternative to the TikTok Research API?

Yes. The Research API is limited to approved non-profit researchers and bans commercial use. FeedMCP is self-serve and allows commercial use of public data under its [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) and [Acceptable Use Policy](https://feedmcp.com/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

### Can I search TikTok videos by region or country?

Yes. Pass `region` as a two-letter country code such as US, GB, JP or DE; the default is US.

### Can I filter by date and sort by likes?

Yes. `time` accepts any, day, week, month, quarter or half_year, and `sort` accepts relevance or likes.

### How do I find TikTok creators by keyword?

`/v1/tiktok/users/search` returns accounts with username, bio, verification, followers, videos and likes received, 20 a page.

### Can I track TikTok trending searches?

`/v1/tiktok/trends/list` returns today’s trending search terms; poll it daily and compare.

### Do I need a TikTok account, cookies or a developer app?

No. Only public data is read; there is no TikTok login, cookie or developer application to maintain.

### Can Claude or ChatGPT search TikTok directly?

Yes. Connect the hosted MCP server `https://api.feedmcp.com/mcp`; see the [TikTok MCP server](https://feedmcp.com/mcp/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

## Related

- [TikTok video search endpoint reference](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [TikTok trending searches endpoint reference](https://feedmcp.com/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [TikTok Comments API: comments and replies](https://feedmcp.com/tiktok-comments-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [All TikTok endpoints and prices](https://feedmcp.com/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Commercial TikTok data APIs compared](https://feedmcp.com/compare/tiktok-commercial-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Is the TikTok API free? Display, Research and Commercial API limits](https://feedmcp.com/official-api-pricing/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)

---

HTML version: https://feedmcp.com/tiktok-search-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site
