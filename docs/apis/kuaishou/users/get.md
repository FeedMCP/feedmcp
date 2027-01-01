---
title: "Kuaishou profile API: $0.03 a call | FeedMCP"
description: "An account: name, Kuaishou ID, bio, avatar, verification, followers, following, videos and likes. $0.03 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/kuaishou/users/get/"
---
[Data APIs](../../../apis.md) / [Kuaishou](../../kuaishou.md)


# Kuaishou profile API

An account: name, Kuaishou ID, bio, avatar, verification, followers, following, videos and likes.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/kuaishou/users/get` |
| ID | `kuaishou.users.get` |
| Price | **$0.03** / call |
| Returns | One Account object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Takes the numeric user ID (`author.id` in a video), not the Kuaishou handle.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | yes | Numeric user ID (author.id in a video) |

## Returned fields

`data.item` is one Account object, with the same fields on every platform:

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

$0.03 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=kuaishou.users.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/kuaishou/users/get?id=974889968" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/kuaishou/users/get",
    params={"id": "974889968"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/kuaishou/users/get?id=974889968", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "kuaishou.users.get",
  "params": {
    "id": "974889968"
  },
  "max_price": "0.03"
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
      "id": "3156297424",
      "platform": "kuaishou",
      "name": "山里露营的小周",
      "handle": "xiaozhou_camp",
      "bio": "每周一次露营",
      "avatar": "https://p2.a.yximgs.com/uhead/a.jpg",
      "url": "https://www.kuaishou.com/profile/3156297424",
      "verified": false,
      "verified_reason": null,
      "metrics": {
        "followers": 451550,
        "following": 10,
        "posts": 305,
        "likes": 5685686
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "kuaishou.users.get",
    "platform": "kuaishou",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.03",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Kuaishou endpoints

- [Kuaishou video search](https://feedmcp.com/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [Kuaishou video](https://feedmcp.com/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Kuaishou video comments](https://feedmcp.com/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Kuaishou account videos](https://feedmcp.com/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [Kuaishou trending](https://feedmcp.com/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Kuaishou Shop best sellers](https://feedmcp.com/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Kuaishou comment replies](https://feedmcp.com/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Kuaishou account search](https://feedmcp.com/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03

## Questions

### How much does the Kuaishou profile endpoint cost?

$0.03 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A video ID is the 3x… code after photoId= in a share link; an account is the numeric user ID (author.id in a video).

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `kuaishou.users.get`.

## Related answers & guides

- [MediaCrawler keeps breaking or requiring login—what is a reliable API alternative?](https://feedmcp.com/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/kuaishou/users/get/](https://feedmcp.com/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
