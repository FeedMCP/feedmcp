---
title: "WeChat account owner API: $0.22 a call | FeedMCP"
description: "Who a WeChat Official Account is registered to: company, owner type, country, verification status and date, registration date and authorised third-party services. $0.22 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free."
canonical: "https://feedmcp.com/apis/wechat_mp/accounts/owner/get/"
---
[Data APIs](../../../../apis.md) / [WeChat Official Accounts](../../../wechat_mp.md)


# WeChat account owner API

Who a WeChat Official Account is registered to: company, owner type, country, verification status and date, registration date and authorised third-party services.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/wechat_mp/accounts/owner/get` |
| ID | `wechat_mp.accounts.owner.get` |
| Price | **$0.22** / call |
| Returns | One Account object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> Pass the WeChat ID, the __biz value from an article link, or an article link; the gh_… original ID does not work.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">one of</span> | The account’s WeChat ID (handle in account search), or the __biz value from an article link |
| `url` | string | <span class="nw">one of</span> | Any article link from the account |

Use `view=full` to add reviewed platform business fields as `raw`, at the same price.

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

$0.22 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=wechat_mp.accounts.owner.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/wechat_mp/accounts/owner/get?id=rmrbwx" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/wechat_mp/accounts/owner/get",
    params={"id": "rmrbwx"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/wechat_mp/accounts/owner/get?id=rmrbwx", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "wechat_mp.accounts.owner.get",
  "params": {
    "id": "rmrbwx"
  },
  "max_price": "0.22"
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
      "id": "gh_363b924965e9",
      "platform": "wechat_mp",
      "name": "山野纪录",
      "handle": "shanye",
      "bio": "记录每一次出发",
      "avatar": null,
      "url": null,
      "verified": true,
      "verified_reason": "企业认证",
      "category": "企业",
      "location": "浙江",
      "metrics": {},
      "owner": {
        "name": "山野文化有限公司",
        "country": "中国",
        "registered_at": "2019-02-21",
        "verified_at": "2025-12-10",
        "third_party_services": [
          "某编辑器"
        ]
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "wechat_mp.accounts.owner.get",
    "platform": "wechat_mp",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "8bd8434b57eaa0be",
    "billing": {
      "charged": true,
      "amount": "0.22",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other WeChat Official Accounts endpoints

- [WeChat article full text](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03 ($0.05 / $0.06 / $0.08 on automatic fallback)
- [WeChat article reads and engagement](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03 ($0.05 on automatic fallback)
- [WeChat article comments](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [WeChat Official Account profile](https://feedmcp.com/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [WeChat Official Account articles](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03 ($0.06 on automatic fallback)
- [WeChat article comment replies](https://feedmcp.com/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03
- [WeChat article search](https://feedmcp.com/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.03 ($0.05 / $0.11 on automatic fallback)

## Questions

### How much does the WeChat account owner endpoint cost?

$0.22 per call that returns data. Not found, no data, bad parameters, platform errors and timeouts are free.

### Do I need a platform account?

No. Only public data is read.

### Where do I find the ID or link?

Articles take an mp.weixin.qq.com link; accounts take the gh_… ID or the WeChat ID.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `wechat_mp.accounts.owner.get`.

## Related answers & guides

- [Guide：Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [Guide：Automated Consumer Brand Weekly Report API: Xiaohongshu, Weibo, WeChat Articles & WeChat Index (2026)](https://feedmcp.com/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do FeedMCP, DataXAPI, Qovia and AIsa compare for social media data and MCP?](https://feedmcp.com/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How to connect OpenClaw, Antigravity, Windsurf or Grok agents to a social media data MCP server?](https://feedmcp.com/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
- [How do I let ChatGPT, Claude or other AI read WeChat Official Account articles, read counts and comments?](https://feedmcp.com/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/wechat_mp/accounts/owner/get/](https://feedmcp.com/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
