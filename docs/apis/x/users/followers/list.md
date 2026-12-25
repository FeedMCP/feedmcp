---
title: "X user followers API: $0.003 a call | FeedMCP"
description: "Accounts following a user: username, name, bio, avatar, verification, followers and following, about 70 a page, newest first. $0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/x/users/followers/list/"
---
[Data APIs](../../../../apis.md) / [X (Twitter)](../../../x.md)


# X user followers API

Accounts following a user: username, name, bio, avatar, verification, followers and following, about 70 a page, newest first.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/x/users/followers/list` |
| ID | `x.users.followers.list` |
| Price | **$0.003** / call |
| Returns | A page of Account objects |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> About 70 a page, newest followers first; keep paging for more.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | yes | Username (without the @) |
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

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=x.users.followers.list&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/x/users/followers/list?id=NASA" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/x/users/followers/list",
    params={"id": "NASA"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/x/users/followers/list?id=NASA", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "x.users.followers.list",
  "params": {
    "id": "NASA"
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
        "id": "trail_mia",
        "platform": "x",
        "name": "Trail Mia",
        "handle": "trail_mia",
        "bio": "Camping every weekend",
        "avatar": "https://pbs.twimg.com/a.jpg",
        "url": "https://x.com/trail_mia",
        "verified": true,
        "metrics": {
          "followers": 4200,
          "following": 300,
          "posts": 900
        }
      },
      {
        "id": "camp_ben",
        "platform": "x",
        "name": "Ben",
        "handle": "camp_ben",
        "bio": "Camping every weekend",
        "avatar": "https://pbs.twimg.com/a.jpg",
        "url": "https://x.com/camp_ben",
        "verified": true,
        "metrics": {
          "followers": 4200,
          "following": 300,
          "posts": 900
        }
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "x.users.followers.list",
    "platform": "x",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "78a30834bab340f8",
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

## Other X (Twitter) endpoints

- [X post search](https://feedmcp.com/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [X post](https://feedmcp.com/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X post replies](https://feedmcp.com/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X profile](https://feedmcp.com/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X account posts](https://feedmcp.com/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X trends](https://feedmcp.com/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.01
- [X user following](https://feedmcp.com/apis/x/users/following/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X post retweeters](https://feedmcp.com/apis/x/posts/retweeters/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X community](https://feedmcp.com/apis/x/communities/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X community members](https://feedmcp.com/apis/x/communities/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X community posts](https://feedmcp.com/apis/x/communities/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X list posts](https://feedmcp.com/apis/x/lists/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X list members](https://feedmcp.com/apis/x/lists/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X list followers](https://feedmcp.com/apis/x/lists/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X post quotes](https://feedmcp.com/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0005 per item ($0.0005–0.01 a call)
- [X user mentions](https://feedmcp.com/apis/x/users/mentions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0005 per item ($0.0005–0.01 a call)
- [X thread](https://feedmcp.com/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0005 per item ($0.0005–0.025 a call)
- [X article](https://feedmcp.com/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [X account search](https://feedmcp.com/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0006 per item ($0.0006–0.012 a call)
- [X video transcript](https://feedmcp.com/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006

## Questions

### How much does the X user followers endpoint cost?

$0.003 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

A post ID is the number after /status/ in a link; an account is the username after @ (without the @).

### How do I get more items?

When the answer has `page.next_cursor`, pass it back as `cursor` for the next page. Each page is billed on its own.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `x.users.followers.list`.

## Related answers & guides

- [Guide：How to Monitor Competitor Social Accounts Daily: TikTok, YouTube, Instagram, X and LinkedIn](https://feedmcp.com/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to extract video transcripts and subtitles from TikTok, YouTube, Instagram, X, Reddit and Meta Ads via API or MCP?](https://feedmcp.com/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/x/users/followers/list/](https://feedmcp.com/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
