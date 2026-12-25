---
title: "Instagram account search API: $0.006 a call | FeedMCP"
description: "Find Instagram accounts by keyword: username, name, avatar, verification and whether private, about 50 in one go, no further pages. $0.006 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/instagram/users/search/"
---
[Data APIs](../../../apis.md) / [Instagram](../../instagram.md)


# Instagram account search API

Find Instagram accounts by keyword: username, name, avatar, verification and whether private, about 50 in one go, no further pages.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/instagram/users/search` |
| ID | `instagram.users.search` |
| Price | **$0.006** / call |
| Returns | A page of Account objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> About 50 in one go, no further pages, and no follower counts; use the profile endpoint for those.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | yes | Search keyword |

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

$0.006 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=instagram.users.search&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/instagram/users/search?keyword=camping" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/instagram/users/search",
    params={"keyword": "camping"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/instagram/users/search?keyword=camping", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "instagram.users.search",
  "params": {
    "keyword": "camping"
  },
  "max_price": "0.006"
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
        "name": "Kayla",
        "handle": "camping.kayla1",
        "bio": null,
        "avatar": "https://scontent.cdninstagram.com/a.jpg",
        "url": "https://www.instagram.com/camping.kayla1/",
        "verified": false,
        "metrics": {},
        "id": "camping.kayla1",
        "platform": "instagram",
        "private": false
      },
      {
        "name": "Kayla",
        "handle": "camping.kayla2",
        "bio": null,
        "avatar": "https://scontent.cdninstagram.com/a.jpg",
        "url": "https://www.instagram.com/camping.kayla2/",
        "verified": false,
        "metrics": {},
        "id": "camping.kayla2",
        "platform": "instagram",
        "private": false
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "instagram.users.search",
    "platform": "instagram",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "78a30834bab340f8",
    "billing": {
      "charged": true,
      "amount": "0.006",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other Instagram endpoints

- [Instagram profile](https://feedmcp.com/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Instagram account posts](https://feedmcp.com/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Instagram post](https://feedmcp.com/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Instagram post comments](https://feedmcp.com/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Instagram hashtag posts](https://feedmcp.com/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Instagram reels search](https://feedmcp.com/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Instagram comment replies](https://feedmcp.com/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Instagram transcript](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the Instagram account search endpoint cost?

$0.006 per successful call, including an empty result (an empty search is still an answer). Bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A post is the shortcode after /p/ or /reel/, or the link itself; accounts take the username (without the @).

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `instagram.users.search`.

## Related answers & guides

- [Guide：Instagram Reels & TikTok Shop API in Python (2026): AI Transcripts, Hashtags & Verified Buyer Reviews](https://feedmcp.com/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can AI read Instagram posts, Reels and comments without logging in?](https://feedmcp.com/answers/can-ai-read-instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How can I export posts and comments from a public Instagram account?](https://feedmcp.com/answers/export-instagram-posts-and-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/instagram/users/search/](https://feedmcp.com/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
