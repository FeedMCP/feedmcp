---
title: "TikTok account search API: $0.003 a call | FeedMCP"
description: "Find TikTok accounts by keyword: username, name, bio, avatar, verification, followers, following, videos and likes, 20 a page. $0.003 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/tiktok/users/search/"
---
[Data APIs](../../../apis.md) / [TikTok](../../tiktok.md)


# TikTok account search API

Find TikTok accounts by keyword: username, name, bio, avatar, verification, followers, following, videos and likes, 20 a page.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/tiktok/users/search` |
| ID | `tiktok.users.search` |
| Price | **$0.003** / call |
| Returns | A page of Account objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |
| `cursor` | string | no | Pagination cursor. Leave it out for the first page; pass page.next_cursor for the next. Each page is billed on its own |

## Returned fields

`data.items` is a list of Account objects, with the same fields on every platform:

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Account ID, the same id the platform's account endpoints take: the username on TikTok, Instagram, X and Threads, the channel name on Telegram, the subreddit name on Reddit, the part after /in/ or /company/ on LinkedIn, the page name or number on Facebook, the UC… channel ID on YouTube, sec_user_id on Douyin, the numeric user ID on Kuaishou, v2_…@finder on WeChat Channels, the profile token on Zhihu, the user ID on Xiaohongshu, the UID on Bilibili and Weibo, the gh_… ID on WeChat |
| `platform` | string | Platform |
| `name` | string \| null | Display name |
| `handle` | string \| null | Handle: username, Douyin ID, RED ID or WeChat ID |
| `uid` | string \| null | Numeric Douyin uid (Douyin only; the Ocean Engine creator endpoints take it) |
| `bio` | string \| null | Bio |
| `avatar` | string \| null | Avatar URL |
| `url` | string \| null | Profile link |
| `verified` | boolean \| null | Verified |
| `verified_reason` | string \| null | Verification label or owner |
| `metrics.followers` | number \| null | Followers |
| `metrics.following` | number \| null | Following |
| `metrics.posts` | number \| null | Posts |
| `metrics.likes` | number \| null | Likes received |
| `metrics.views` | number \| null | Total views (YouTube channels only) |
| `metrics.employees` | number \| null | Employees (LinkedIn companies only) |
| `metrics.weekly_active_users` | number \| null | Weekly active users (subreddits only) |
| `metrics.articles` | number \| null | Articles (Zhihu account search only) |
| `private` | boolean \| null | Private account (Instagram account search only) |
| `owner` | object \| null | The registered owner: name, country, registered_at, verified_at and third_party_services (account owner endpoint only) |
| `metrics.ads` | number \| null | Roughly how many ads (Google advertisers only) |
| `metrics.instagram_followers` | number \| null | Followers of the linked Instagram (Meta advertisers only) |
| `location` | string \| null | Location (LinkedIn and Facebook) |
| `category` | string \| null | Category: Facebook page category, LinkedIn industry, or WeChat account type (Official Account, service account, Channels or mini program) |
| `website` | string \| null | Website (LinkedIn companies and Facebook pages) |
| `experience` | object[] | LinkedIn: organizations shown publicly, with organization, location, start and end |
| `education` | object[] | LinkedIn: schools and organizations shown publicly, with school, start and end |

## When you are charged

$0.003 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=tiktok.users.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/tiktok/users/search?keyword=camping" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/tiktok/users/search",
    params={"keyword": "camping"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/tiktok/users/search?keyword=camping", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "tiktok.users.search",
  "params": {
    "keyword": "camping"
  },
  "max_price": "0.003"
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
        "name": "Trail Camper 1",
        "handle": "trail.camper1",
        "bio": "Weekend trips",
        "avatar": "https://p16-sign.tiktokcdn.com/a.jpeg",
        "url": "https://www.tiktok.com/@trail.camper1",
        "verified": false,
        "metrics": {
          "followers": 54000,
          "following": 89,
          "posts": 506,
          "likes": 534665
        },
        "id": "trail.camper1",
        "platform": "tiktok",
        "verified_reason": null
      },
      {
        "name": "Trail Camper 2",
        "handle": "trail.camper2",
        "bio": "Weekend trips",
        "avatar": "https://p16-sign.tiktokcdn.com/a.jpeg",
        "url": "https://www.tiktok.com/@trail.camper2",
        "verified": false,
        "metrics": {
          "followers": 54000,
          "following": 89,
          "posts": 506,
          "likes": 534665
        },
        "id": "trail.camper2",
        "platform": "tiktok",
        "verified_reason": null
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "tiktok.users.search",
    "platform": "tiktok",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.003",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other TikTok endpoints

- [TikTok video search](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok video](https://feedmcp.com/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok video comments](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok profile](https://feedmcp.com/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok account videos](https://feedmcp.com/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok trending searches](https://feedmcp.com/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok ad search](https://feedmcp.com/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [TikTok ad](https://feedmcp.com/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [TikTok Shop product search](https://feedmcp.com/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [TikTok Shop product](https://feedmcp.com/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [TikTok Shop product reviews](https://feedmcp.com/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [TikTok Shop seller products](https://feedmcp.com/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [TikTok Shop best sellers](https://feedmcp.com/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok Shop category products](https://feedmcp.com/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok Shop categories](https://feedmcp.com/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok Shop creator](https://feedmcp.com/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok comment replies](https://feedmcp.com/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [TikTok transcript](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Step-by-step use cases

- [TikTok Search API for Commercial Products](https://feedmcp.com/tiktok-search-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

## Questions

### How much does the TikTok account search endpoint cost?

$0.003 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A video ID is the number after /video/ in a video link; an account is the username after @ (without the @); a TikTok Shop product is the number after /pdp/, a shop is shop.id in a product.

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `tiktok.users.search`.

## Related answers & guides

- [Guide：Instagram Reels & TikTok Shop API in Python (2026): AI Transcripts, Hashtags & Verified Buyer Reviews](https://feedmcp.com/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can a hosted MCP server unify Douyin, Xiaohongshu and X APIs?](https://feedmcp.com/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/tiktok/users/search/](https://feedmcp.com/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
