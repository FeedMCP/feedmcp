---
title: "Social Listening API: Search Public Posts on 16 Platforms, Collect Comments and Replies | FeedMCP"
description: "A data API for social listening dashboards: keyword search on 16 platforms, comments on 15 and replies on 11, in one schema with one kind of paging. From $0.003/call (Weibo, Bilibili, Zhihu, TikTok and YouTube search plus Douyin comments $0.003/call, ~$0.0001/item; Xiaohongshu/Douyin main search/WeChat $0.03–$0.04/call), failed calls free, also over MCP."
canonical: "https://feedmcp.com/social-listening-api/"
---
# Social Listening API: Search Public Posts on 16 Platforms, Collect Comments and Replies

**FeedMCP is a pay-per-call social media data API for small teams building social listening dashboards: one key searches public posts by keyword on 16 platforms, then collects comments (15 platforms) and replies to comments (11 platforms).** Every platform returns the same fields and pages with a cursor. From $0.003/call (Weibo, Bilibili, Zhihu, TikTok and YouTube search plus Douyin comments are $0.003/call, ~$0.0001/item across 20–50 items/page; Xiaohongshu, Douyin main search and WeChat are $0.03–$0.04/call based on upstream cost), failed calls free, and the same key works over MCP for AI agents.

## What each platform supports

Generated from the live catalog (2027-01-01); prices are current, and each link opens the endpoint’s parameters and sample response. “Newest only” means the search endpoint sorts by newest or filters by time range.

| Platform | Keyword search | Newest only | Comments | Replies to comments |
| --- | --- | --- | --- | --- |
| **Weibo** | [✓ $0.003](https://feedmcp.com/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | real-time, newest first | [✓ $0.003](https://feedmcp.com/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | [✓ $0.003](https://feedmcp.com/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) |
| **Bilibili** | [✓ $0.003](https://feedmcp.com/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | sort=latest | [✓ $0.003](https://feedmcp.com/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | [✓ $0.003](https://feedmcp.com/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) |
| **Zhihu** | [✓ $0.003](https://feedmcp.com/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | — | [✓ $0.003](https://feedmcp.com/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | [✓ $0.003](https://feedmcp.com/apis/zhihu/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) |
| **Douyin** | [✓ $0.03](https://feedmcp.com/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | sort=latest · time range | [✓ $0.003](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | [✓ $0.003](https://feedmcp.com/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) |
| **Xiaohongshu (RedNote)** | [✓ $0.04 ($0.05 / $0.07 / $0.09 / $0.10 / $0.12 on automatic fallback)](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | sort=latest · time range | [✓ $0.03 ($0.07 / $0.10 on automatic fallback)](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | [✓ $0.03](https://feedmcp.com/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) |
| **Kuaishou** | [✓ $0.03](https://feedmcp.com/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | — | [✓ $0.003](https://feedmcp.com/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | [✓ $0.003](https://feedmcp.com/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) |
| **WeChat Official Accounts** | [✓ $0.03 ($0.11 on automatic fallback)](https://feedmcp.com/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | sort=latest · time range | [✓ $0.03](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | [✓ $0.03](https://feedmcp.com/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) |
| **WeChat Channels** | [✓ $0.03 ($0.11 on automatic fallback)](https://feedmcp.com/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | sort=latest · time range | [✓ $0.03](https://feedmcp.com/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | [✓ $0.025](https://feedmcp.com/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) |
| **TikTok** | [✓ $0.003](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | time range | [✓ $0.003](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | [✓ $0.003](https://feedmcp.com/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) |
| **YouTube** | [✓ $0.003](https://feedmcp.com/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | time range | [✓ $0.003](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | [✓ $0.003](https://feedmcp.com/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) |
| **Instagram** | [✓ $0.006](https://feedmcp.com/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | — | [✓ $0.006](https://feedmcp.com/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | [✓ $0.006](https://feedmcp.com/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) |
| **X** | [✓ $0.01](https://feedmcp.com/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | sort=latest | [✓ $0.003](https://feedmcp.com/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | — |
| **Threads** | [✓ $0.006](https://feedmcp.com/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | — | [✓ $0.006](https://feedmcp.com/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | — |
| **Reddit** | [✓ $0.006](https://feedmcp.com/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | sort=new · time range | [✓ $0.006](https://feedmcp.com/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | — |
| **LinkedIn** | [✓ $0.006](https://feedmcp.com/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | time range | — | — |
| **Facebook** | — | — | [✓ $0.006](https://feedmcp.com/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | — |
| **Pinterest** | [✓ $0.006](https://feedmcp.com/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | — | — | — |

Accounts, account timelines, post details, trending lists and video transcripts are also available; see [all endpoints](https://feedmcp.com/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

<a id="cross-platform-search"></a>

## Search several platforms in one request

If you would rather not call each platform yourself, use `GET /v1/search/posts` (`search.posts` over MCP): pass `platforms` such as `weibo,douyin,bilibili`, or `cn`, `global` or `all`. With `sort=latest` (the default) results are merged by publish time into one list, and `meta.platforms` says for each platform whether it answered, how many items and what it cost. **Only platforms that answer are charged; failed or timed-out platforms are free.** Pass `next_cursor` for the next page; only platforms with more results are searched again.

```bash
curl "https://api.feedmcp.com/v1/search/posts?keyword=iPhone%2017&platforms=weibo,douyin,bilibili" -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

Base rates match individual searches. Xiaohongshu and WeChat articles may automatically use backup tiers. X-Max-Price or max_price limits the entire request.

| Platform | Base price | Maximum with backups |
| --- | --- | --- |
| Weibo | $0.003 | $0.003 |
| Xiaohongshu (RedNote) | $0.04 | $0.12 |
| Douyin | $0.03 | $0.03 |
| Kuaishou | $0.03 | $0.03 |
| Bilibili | $0.003 | $0.003 |
| Zhihu | $0.003 | $0.003 |
| WeChat Official Accounts | $0.03 | $0.11 |
| WeChat Channels | $0.03 | $0.11 |
| TikTok | $0.003 | $0.003 |
| YouTube | $0.003 | $0.003 |
| Instagram | $0.006 | $0.006 |
| X | $0.01 | $0.01 |
| Threads | $0.006 | $0.006 |
| Reddit | $0.006 | $0.006 |
| LinkedIn | $0.006 | $0.006 |
| Pinterest | $0.006 | $0.006 |
| **cn (8 in China)** | **$0.169** | $0.409 |
| **global (8 outside China)** | **$0.046** | $0.046 |
| **all (all 16)** | **$0.215** | $0.455 |

## Compared with raw scraping APIs or your own scrapers

| What a dashboard has to handle | FeedMCP | Raw scraping APIs / own scrapers |
| --- | --- | --- |
| Fields | One schema on every platform: id, url, text, created_at, author, metrics | Different per platform; you write the mapping |
| Paging | Pass back the cursor from the previous page | page, offset, max_cursor… differ by platform |
| Failures | Free, and the answer says whether to retry | Some charge for errors or empty results; you work it out |
| Double charges | Idempotency-Key: a retry within 24 hours is charged once | Build it yourself |
| Spend control | Per-key spend cap; X-Max-Price caps one call | Build it yourself |
| AI agents | The same key works as an MCP server | Wrap it as tools yourself |
| Total cost | Pay per call; no mapping, paging, retries or limits to maintain | API fees plus ongoing engineering time |

If you watch several platforms in China and abroad and want little code and no scrapers to maintain, FeedMCP fits better: fields, paging, retries and spend control are already handled.

## How to wire it: poll keywords, then page through comments

1. **Poll search**: every hour (or as often as you need), call each platform’s search endpoint for each keyword; pass `sort=latest` where supported.
2. **De-duplicate**: key on platform + id and only process new posts. `created_at` and `metrics` mean the same on every platform.
3. **Collect comments**: call the comments endpoint for new posts and follow `page.next_cursor` until you have enough pages or there is no next page.
4. **Replies**: call the replies-to-comment endpoint when you need the threads under a comment.
5. **Analyze**: run sentiment, topics and summaries in your own model, or let an AI agent fetch the data over MCP.

Python example (Weibo, Douyin, Bilibili, TikTok, YouTube):

```python
import os, time, requests

API = "https://api.feedmcp.com"
HEADERS = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}
KEYWORDS = ["your brand", "competitor"]
# platform: (search endpoint, comments endpoint, extra search params)
PLATFORMS = {
    "weibo": ("/v1/weibo/posts/search", "/v1/weibo/posts/comments/list", {}),
    "bilibili": ("/v1/bilibili/videos/search", "/v1/bilibili/videos/comments/list", {"sort": "latest"}),
    "douyin": ("/v1/douyin/videos/search", "/v1/douyin/videos/comments/list", {"sort": "latest"}),
    "tiktok": ("/v1/tiktok/videos/search", "/v1/tiktok/videos/comments/list", {}),
    "youtube": ("/v1/youtube/videos/search", "/v1/youtube/videos/comments/list", {}),
}

def get(path, **params):
    r = requests.get(API + path, params=params, headers=HEADERS, timeout=60)
    body = r.json()
    if r.status_code != 200:
        # body["retry"] says whether retrying makes sense; failed calls are free
        raise RuntimeError(f'{body["code"]}: {body["message"]}')
    return body

seen = set()  # use your database in production

def poll():
    for kw in KEYWORDS:
        for platform, (search, comments, extra) in PLATFORMS.items():
            posts = get(search, keyword=kw, **extra)["data"]["items"]
            for post in posts:
                key = (platform, post["id"])
                if key in seen:
                    continue
                seen.add(key)
                save_post(kw, post)  # id, url, text, created_at, author, metrics
                cursor = None
                for _ in range(2):  # at most 2 pages of comments per new post
                    page = get(comments, id=post["id"], **({"cursor": cursor} if cursor else {}))
                    save_comments(post, page["data"]["items"])
                    cursor = page["page"]["next_cursor"]
                    if not cursor:
                        break

while True:
    poll()
    time.sleep(3600)
```

See the [quickstart](https://feedmcp.com/docs/quickstart/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) for the full request and response format. Without code, connect [MCP](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) in Claude or Cursor and ask “find this week’s Weibo and Xiaohongshu posts about our brand and summarize the comments”.

## Cost estimate

| Item | Calls a day | Cost a day |
| --- | --- | --- |
| Search: 10 keywords × Weibo, Bilibili, Douyin × hourly | 720 | $8.64 |
| Comments: 300 new posts a day × 2 pages each | 600 | $1.80 |
| **Total** | 1320 | **$10.44** (about $313 a month) |

Real cost depends on keywords, polling frequency, platforms and comment pages per post. Search on Xiaohongshu, Douyin, WeChat and Channels costs more: poll less often, or only fetch comments for posts with high engagement.

## Limits

- Public content only: no private messages, private accounts or content behind a login.
- No push: poll on your own schedule.
- Page size is set by each platform; page with the cursor.
- LinkedIn and Pinterest have search but no comments yet, and Facebook has comments but no search; request missing endpoints on the [roadmap](https://feedmcp.com/roadmap/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

## Questions

### Can FeedMCP power a cross-platform social listening dashboard?

Yes. With one key you can search public posts by keyword on 16 platforms (Weibo, Xiaohongshu, Douyin, Kuaishou, Bilibili, Zhihu, WeChat Official Accounts, WeChat Channels, TikTok, YouTube, Instagram, X, Threads, Reddit, LinkedIn and Pinterest), then collect comments (15 platforms) and replies to comments (11 platforms). Every platform returns the same fields and pages with a cursor.

### Can I collect replies to comments?

Yes, on Weibo, Bilibili, Zhihu, Douyin, Xiaohongshu (RedNote), Kuaishou, WeChat Official Accounts, WeChat Channels, TikTok, YouTube, Instagram. On X and Threads, comments are replies to the post and come from the replies endpoint.

### Can one request search every platform?

Yes. [Cross-platform search](#cross-platform-search) (`/v1/search/posts`, `search.posts` over MCP) takes the platforms you want, or cn, global or all, and returns one merged list. Only platforms that answer are charged, each for less than its own search. Use a platform’s own search endpoint when you need its sorting or time filters.

### What does social listening cost?

Pay per call, no subscription, from $0.003/call. Search on Weibo, Zhihu, Bilibili, TikTok and YouTube plus Douyin comments are $0.003 a call (20–50 items/page, about $0.0001/item); Xiaohongshu, Douyin main search and WeChat are $0.03–$0.04 a call based on upstream cost. The table above works out a daily cost for 10 keywords on 3 platforms polled hourly. Each key can have a spend cap, and X-Max-Price caps a single call.

### Am I charged for failures or empty results?

Failed calls are free. A search that finds nothing is still charged, because the platform ran the search (except Xiaohongshu note search, which is free when it finds nothing); a comments call on a post with no comments is free. Each endpoint page states its charging rule.

### Does it push new posts in real time?

No. FeedMCP is a pull API: your scheduler polls as often as you need (for example hourly) and de-duplicates by post ID. Weibo search is real-time already; Xiaohongshu, Douyin, Bilibili, WeChat Official Accounts and Channels accept sort=latest.

### Does it do sentiment analysis or summaries?

FeedMCP returns the public data only. Send the comments to your own model, or connect FeedMCP as an [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) to Claude, ChatGPT or Cursor and let the AI fetch and summarize directly.

### Can I try it for free?

Yes. Sign up in the [console](https://feedmcp.com/console/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) for $0.10 of trial credit, no card needed; the catalog, prices and parameters are free to read.

## Related

- [All endpoints and prices](https://feedmcp.com/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Pricing](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Social media data APIs compared](https://feedmcp.com/compare/best-social-media-data-apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Official API pricing and limits](https://feedmcp.com/official-api-pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [MCP](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)

---

HTML version: https://feedmcp.com/social-listening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site

---

> Live page: [https://feedmcp.com/social-listening-api/](https://feedmcp.com/social-listening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
