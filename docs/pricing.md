---
title: "Social Media API Pricing: From $0.003/Call ($0.0005/Item), $0.10 Free Trial, Failures Free | FeedMCP"
description: "Pay-per-call social media API with no monthly subscription and balances that never expire. From $0.0005/item and $0.003/call (64% ≤ $0.006: TikTok, YouTube, Weibo, Zhihu, Bilibili & Douyin comments $0.003; Xiaohongshu/WeChat $0.03–$0.04). $0.10 free trial (no card, up to 33 calls), $10 min top-up, failed calls $0.00."
canonical: "https://feedmcp.com/pricing/"
---
# Social Media Data API Pricing

Pure pay-per-call pricing from **$0.0005/item and $0.003/call (64% of endpoints ≤ $0.006/call)** — TikTok, YouTube, Weibo, Zhihu and Bilibili search plus Douyin comments/trends are **$0.003/call** (~$0.0001/item across 20–50 normalized items/page), while Xiaohongshu, Douyin main search and WeChat are transparently priced by upstream cost ($0.03–$0.04/call). No monthly subscription, balances never expire, and **failed calls cost $0.00**. Sign up with email for **$0.10 free trial credit** (no card required, up to 33 calls on `$0.003` endpoints). Self-serve top-ups start at **$10** (card, WeChat Pay, Alipay, Apple Pay); top-ups from $25 get 5% extra, up to 20%, and your first top-up of $25+ gets another $5. Every $100 in net payments across orders, including past payments, earns another $5.

> **Price book 11** · Examples use base rates. Some endpoints switch automatically to higher backup tiers. Trial accounts may use a higher tier first. Set X-Max-Price or MCP max_price to limit charges. Without a limit, available credit and key caps determine eligible tiers. See meta.billing for actual charges.

## Pricing & free trial at a glance

| Item | Details |
| --- | --- |
| Popular base rates | Weibo/Zhihu/Bilibili (including search) **$0.003**; Douyin details/comments/trends/index video search **$0.003**, main search **$0.03**; TikTok/YouTube/Instagram base **$0.003**; Xiaohongshu comments **$0.03**, search **$0.04**; WeChat **$0.03** |
| Starting & per-item cost | From **$0.0005/item** (X) and **$0.003/call** (**64% ≤ $0.006/call**); each page returns 20–50 normalized items (~**$0.0001/item** on $0.003 endpoints) |
| Free trial | **$0.10** on sign-up (no card): 33 calls to `$0.003` endpoints (TikTok, YouTube, Douyin comments/trends, Weibo, Zhihu, Bilibili) or 3 calls to `$0.03` endpoints (Xiaohongshu comments, WeChat, Douyin search) |
| Minimum top-up | **$10 minimum** (never expires, no subscription) via card, WeChat Pay, Alipay, Apple Pay or Google Pay; instant credit |
| Top-up bonuses | First top-up of $25+ gets **$5** extra, stacked with **5%–20%** tier bonuses (e.g. first $25 top-up credits $31.25) |
| Failures & guardrails | **$0.00** on errors, timeouts and missing objects; protected by per-key spend caps, `X-Max-Price` and 24h `Idempotency-Key` |
| Base rates per call | $0.003 / $0.006 / $0.0062 / $0.007 / $0.0079 / $0.0081 / $0.0086 / $0.0087 / $0.0093 / $0.0099 / $0.01 / $0.0116 / $0.0124 / $0.0145 / $0.0155 / $0.0159 / $0.0203 / $0.0209 / $0.0233 / $0.025 / $0.03 / $0.0355 / $0.04 / $0.0465 / $0.0543 / $0.0558 / $0.06 / $0.062 / $0.0698 / $0.0775 / $0.09 / $0.1008 / $0.22 / $0.2511 (per-item $0.0005 / $0.0006 / $0.0038) |
| Cross-platform search | All 16 platforms at base rates $0.215, up to $0.455 with automatic fallback. Only successful platforms are billed. |
| Backup rates | $0.05 / $0.06 / $0.07 / $0.08 / $0.09 / $0.10 / $0.11 / $0.12 / $0.15 (only when high-friction endpoints auto-failover; see below) |

## What real tasks cost

| Typical workflow | Endpoints used | Estimated cost |
| --- | --- | --- |
| Daily 4-platform hot search digest (Weibo + Zhihu + Bilibili + Douyin) | `*.trends.list` × 4 | **$0.012 / run** (~**$0.36 / 30 days**) |
| Bilibili, Weibo or Zhihu search + 10 pages of comments | `search` ($0.003) + `comments.list` × 10 | **$0.033** |
| Douyin keyword video search + 5 pages of comments | `douyin.videos.search` + `comments.list` × 5 | **$0.045** |
| WeChat article search + full text + stats + comments | `articles.search` + `get` + `stats` + `comments.list` | **$0.12** |
| Xiaohongshu note search + 3 pages of comments | `xiaohongshu.notes.search` + `comments.list` × 3 | **$0.13** |

## Top up & bonuses

Instant self-serve top-up is available in the [console](https://feedmcp.com/console/top-up/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) starting at **$10** (card, WeChat Pay, Alipay, Apple Pay, Google Pay; credited within seconds). Enterprise top-ups and invoices can also be requested on the same page.

Larger single top-ups get extra credit at the same prices. Your first top-up of $25+ gets another **$5**. Bonus credit never expires, works on every endpoint, and cannot be withdrawn or transferred.

Every $100 in net payments across orders, including past payments, earns another $5. Excess carries over. Trial credits and bonuses do not count. Rewards stack with tier and first bonuses. After a $25 payment, a $75 top-up adds $86 including a $6 tier bonus and a $5 cumulative bonus. Refunds reduce qualifying payments.

| Single top-up | Bonus | Credit with tier bonus only |
| --- | --- | --- |
| $10 – $24 | None | $10 → $10 |
| $25 – $49 | +5% | $25 → $26.25 |
| $50 – $99 | +8% | $50 → $54 |
| $100 – $199 | +12% | $100 → $112 |
| $200 – $499 | +15% | $200 → $230 |
| $500+ | +20% | $500 → $600 |

## Billing rules

| Case | Charged |
| --- | --- |
| Data returned | Yes, the listed price |
| Empty search results | Yes (an empty result is still an answer), except Xiaohongshu note search |
| Empty trending list | No (the platform did not answer; retry) |
| No data from other endpoints | No |
| Object not found or deleted | No |
| Bad parameters, platform error, timeout | No |
| Retry with the same Idempotency-Key | Not charged twice |
| Pagination | Each page is billed |
| Per-item endpoints | Per item returned, with a floor and a cap per call |

## Price of all 311 endpoints

### TikTok

| Endpoint | ID | Per call |
| --- | --- | --- |
| [TikTok video search](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.videos.search` | $0.003 |
| [TikTok video](https://feedmcp.com/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.videos.get` | $0.003 |
| [TikTok video comments](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.videos.comments.list` | $0.003 |
| [TikTok profile](https://feedmcp.com/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.users.get` | $0.003 |
| [TikTok account videos](https://feedmcp.com/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.users.videos.list` | $0.003 |
| [TikTok trending searches](https://feedmcp.com/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.trends.list` | $0.003 |
| [TikTok ad search](https://feedmcp.com/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.ads.search` | $0.006 |
| [TikTok ad](https://feedmcp.com/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.ads.get` | $0.006 |
| [TikTok Shop product search](https://feedmcp.com/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.shop.products.search` | $0.006 |
| [TikTok Shop product](https://feedmcp.com/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.shop.products.get` | $0.006 |
| [TikTok Shop product reviews](https://feedmcp.com/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.shop.products.reviews.list` | $0.006 |
| [TikTok Shop seller products](https://feedmcp.com/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.shop.sellers.products.list` | $0.006 |
| [TikTok Shop best sellers](https://feedmcp.com/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.shop.bestsellers.list` | $0.003 |
| [TikTok Shop category products](https://feedmcp.com/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.shop.categories.products.list` | $0.003 |
| [TikTok Shop categories](https://feedmcp.com/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.shop.categories.list` | $0.003 |
| [TikTok Shop creator](https://feedmcp.com/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.shop.creators.get` | $0.003 |
| [TikTok comment replies](https://feedmcp.com/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.videos.comments.replies.list` | $0.003 |
| [TikTok account search](https://feedmcp.com/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.users.search` | $0.003 |
| [TikTok transcript](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `tiktok.videos.transcript.get` | $0.006 |

### YouTube

| Endpoint | ID | Per call |
| --- | --- | --- |
| [YouTube video search](https://feedmcp.com/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `youtube.videos.search` | $0.003 |
| [YouTube video](https://feedmcp.com/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `youtube.videos.get` | $0.003 |
| [YouTube video comments](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `youtube.videos.comments.list` | $0.003 |
| [YouTube channel](https://feedmcp.com/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `youtube.channels.get` | $0.003 |
| [YouTube channel videos](https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `youtube.channels.videos.list` | $0.003 |
| [YouTube comment replies](https://feedmcp.com/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `youtube.videos.comments.replies.list` | $0.003 |
| [YouTube channel search](https://feedmcp.com/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `youtube.channels.search` | $0.003 |
| [YouTube transcript](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `youtube.videos.transcript.get` | $0.006 |

### Instagram

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Instagram profile](https://feedmcp.com/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `instagram.users.get` | $0.003 |
| [Instagram account posts](https://feedmcp.com/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `instagram.users.posts.list` | $0.006 |
| [Instagram post](https://feedmcp.com/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `instagram.posts.get` | $0.006 |
| [Instagram post comments](https://feedmcp.com/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `instagram.posts.comments.list` | $0.006 |
| [Instagram hashtag posts](https://feedmcp.com/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `instagram.hashtags.posts.list` | $0.006 |
| [Instagram reels search](https://feedmcp.com/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `instagram.reels.search` | $0.006 |
| [Instagram comment replies](https://feedmcp.com/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `instagram.posts.comments.replies.list` | $0.006 |
| [Instagram account search](https://feedmcp.com/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `instagram.users.search` | $0.006 |
| [Instagram transcript](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `instagram.posts.transcript.get` | $0.006 |

### X (Twitter)

| Endpoint | ID | Per call |
| --- | --- | --- |
| [X post search](https://feedmcp.com/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.posts.search` | $0.01 |
| [X post](https://feedmcp.com/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.posts.get` | $0.003 |
| [X post replies](https://feedmcp.com/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.posts.replies.list` | $0.003 |
| [X profile](https://feedmcp.com/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.users.get` | $0.003 |
| [X account posts](https://feedmcp.com/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.users.posts.list` | $0.003 |
| [X trends](https://feedmcp.com/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.trends.list` | $0.01 |
| [X user followers](https://feedmcp.com/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.users.followers.list` | $0.003 |
| [X user following](https://feedmcp.com/apis/x/users/following/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.users.following.list` | $0.003 |
| [X post retweeters](https://feedmcp.com/apis/x/posts/retweeters/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.posts.retweeters.list` | $0.003 |
| [X community](https://feedmcp.com/apis/x/communities/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.communities.get` | $0.003 |
| [X community members](https://feedmcp.com/apis/x/communities/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.communities.members.list` | $0.003 |
| [X community posts](https://feedmcp.com/apis/x/communities/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.communities.posts.list` | $0.003 |
| [X list posts](https://feedmcp.com/apis/x/lists/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.lists.posts.list` | $0.003 |
| [X list members](https://feedmcp.com/apis/x/lists/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.lists.members.list` | $0.003 |
| [X list followers](https://feedmcp.com/apis/x/lists/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.lists.followers.list` | $0.003 |
| [X post quotes](https://feedmcp.com/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.posts.quotes.list` | $0.0005 per item ($0.0005–0.01 a call) |
| [X user mentions](https://feedmcp.com/apis/x/users/mentions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.users.mentions.list` | $0.0005 per item ($0.0005–0.01 a call) |
| [X thread](https://feedmcp.com/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.posts.thread.list` | $0.0005 per item ($0.0005–0.025 a call) |
| [X article](https://feedmcp.com/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.posts.article.get` | $0.003 |
| [X account search](https://feedmcp.com/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.users.search` | $0.0006 per item ($0.0006–0.012 a call) |
| [X video transcript](https://feedmcp.com/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `x.posts.transcript.get` | $0.006 |

### Threads

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Threads post search](https://feedmcp.com/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `threads.posts.search` | $0.006 |
| [Threads post](https://feedmcp.com/apis/threads/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `threads.posts.get` | $0.006 |
| [Threads post replies](https://feedmcp.com/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `threads.posts.replies.list` | $0.006 |
| [Threads profile](https://feedmcp.com/apis/threads/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `threads.users.get` | $0.006 |
| [Threads user posts](https://feedmcp.com/apis/threads/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `threads.users.posts.list` | $0.006 |

### Telegram

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Telegram channel](https://feedmcp.com/apis/telegram/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `telegram.channels.get` | $0.003 |
| [Telegram channel messages](https://feedmcp.com/apis/telegram/channels/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `telegram.channels.posts.list` | $0.003 |
| [Telegram message](https://feedmcp.com/apis/telegram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `telegram.posts.get` | $0.003 |

### Reddit

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Reddit post search](https://feedmcp.com/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `reddit.posts.search` | $0.006 |
| [Subreddit posts](https://feedmcp.com/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `reddit.subreddits.posts.list` | $0.006 |
| [Reddit post](https://feedmcp.com/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `reddit.posts.get` | $0.006 |
| [Reddit post comments](https://feedmcp.com/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `reddit.posts.comments.list` | $0.006 |
| [Subreddit](https://feedmcp.com/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `reddit.subreddits.get` | $0.006 |
| [Reddit video transcript](https://feedmcp.com/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `reddit.posts.transcript.get` | $0.006 |

### LinkedIn

| Endpoint | ID | Per call |
| --- | --- | --- |
| [LinkedIn post search](https://feedmcp.com/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `linkedin.posts.search` | $0.006 |
| [LinkedIn post](https://feedmcp.com/apis/linkedin/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `linkedin.posts.get` | $0.006 |
| [LinkedIn profile](https://feedmcp.com/apis/linkedin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `linkedin.users.get` | $0.006 |
| [LinkedIn company](https://feedmcp.com/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `linkedin.companies.get` | $0.006 |
| [LinkedIn company posts](https://feedmcp.com/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `linkedin.companies.posts.list` | $0.006 |
| [LinkedIn ad search](https://feedmcp.com/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `linkedin.ads.search` | $0.006 |
| [LinkedIn ad](https://feedmcp.com/apis/linkedin/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `linkedin.ads.get` | $0.006 |
| [LinkedIn video transcript](https://feedmcp.com/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `linkedin.posts.transcript.get` | $0.006 |

### Facebook

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Facebook page](https://feedmcp.com/apis/facebook/pages/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `facebook.pages.get` | $0.006 |
| [Facebook page posts](https://feedmcp.com/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `facebook.pages.posts.list` | $0.006 |
| [Facebook post](https://feedmcp.com/apis/facebook/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `facebook.posts.get` | $0.006 |
| [Facebook post comments](https://feedmcp.com/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `facebook.posts.comments.list` | $0.006 |
| [Facebook video transcript](https://feedmcp.com/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `facebook.posts.transcript.get` | $0.006 |
| [Facebook Marketplace search](https://feedmcp.com/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `facebook.marketplace.products.search` | $0.006 |
| [Facebook Marketplace listing](https://feedmcp.com/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `facebook.marketplace.products.get` | $0.003 |

### Pinterest

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Pinterest search](https://feedmcp.com/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `pinterest.pins.search` | $0.006 |
| [Pinterest pin](https://feedmcp.com/apis/pinterest/pins/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `pinterest.pins.get` | $0.006 |
| [Pinterest board pins](https://feedmcp.com/apis/pinterest/boards/pins/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `pinterest.boards.pins.list` | $0.006 |

### Meta Ad Library

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Meta ad search](https://feedmcp.com/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `meta.ads.search` | $0.006 |
| [Meta advertiser ads](https://feedmcp.com/apis/meta/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `meta.advertisers.ads.list` | $0.006 |
| [Meta ad](https://feedmcp.com/apis/meta/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `meta.ads.get` | $0.006 |
| [Meta advertiser search](https://feedmcp.com/apis/meta/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `meta.advertisers.search` | $0.006 |
| [Meta ad transcript](https://feedmcp.com/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `meta.ads.transcript.get` | $0.006 |

### Google Ads Transparency

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Google advertiser ads](https://feedmcp.com/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google.advertisers.ads.list` | $0.006 |
| [Google ad](https://feedmcp.com/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google.ads.get` | $0.006 |
| [Google advertiser search](https://feedmcp.com/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google.advertisers.search` | $0.006 |

### Xiaohongshu (RedNote)

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Xiaohongshu note](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.notes.get` | $0.03 ($0.07 / $0.10 on automatic fallback) |
| [Xiaohongshu note comments](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.notes.comments.list` | $0.03 ($0.07 / $0.10 on automatic fallback) |
| [Xiaohongshu creator profile](https://feedmcp.com/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.users.get` | $0.03 |
| [Xiaohongshu creator notes](https://feedmcp.com/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.users.notes.list` | $0.03 |
| [Xiaohongshu note search](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.notes.search` | $0.04 ($0.05 / $0.07 / $0.09 / $0.10 / $0.12 on automatic fallback) |
| [Xiaohongshu comment replies](https://feedmcp.com/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.notes.comments.replies.list` | $0.03 |
| [Xiaohongshu account search](https://feedmcp.com/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.users.search` | $0.03 |
| [PGY blogger search](https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.pgy.creators.search` | $0.06 |
| [PGY blogger profile](https://feedmcp.com/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.pgy.creators.get` | $0.06 |
| [PGY blogger overview](https://feedmcp.com/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.pgy.creators.metrics` | $0.06 |
| [PGY blogger note performance](https://feedmcp.com/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.pgy.creators.performance` | $0.06 |
| [PGY blogger daily figures](https://feedmcp.com/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.pgy.creators.costs.history` | $0.06 |
| [PGY blogger follower profile](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.pgy.creators.followers.get` | $0.06 |
| [PGY blogger follower quality](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.pgy.creators.followers.metrics` | $0.06 |
| [PGY blogger follower history](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.pgy.creators.followers.history` | $0.06 |
| [PGY blogger notes](https://feedmcp.com/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.pgy.creators.notes.list` | $0.06 |
| [PGY similar bloggers](https://feedmcp.com/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.pgy.creators.similar.list` | $0.06 |
| [PGY note figures](https://feedmcp.com/apis/xiaohongshu/pgy/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.pgy.notes.get` | $0.06 |
| [PGY trending notes](https://feedmcp.com/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.pgy.notes.trending` | $0.06 |
| [PGY keyword overview](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.pgy.keywords.metrics` | $0.06 |
| [PGY keyword daily index](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.pgy.keywords.history` | $0.06 |
| [PGY related keywords](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.pgy.keywords.related` | $0.06 |
| [Xiaohongshu shop product search](https://feedmcp.com/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.shop.products.search` | $0.025 |
| [Xiaohongshu shop product](https://feedmcp.com/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.shop.products.get` | $0.025 |
| [Xiaohongshu product reviews](https://feedmcp.com/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xiaohongshu.shop.products.reviews.list` | $0.0086 |

### Douyin

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Douyin video](https://feedmcp.com/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.videos.get` | $0.003 |
| [Douyin video comments](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.videos.comments.list` | $0.003 |
| [Douyin account](https://feedmcp.com/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.users.get` | $0.003 |
| [Douyin account videos](https://feedmcp.com/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.users.videos.list` | $0.003 |
| [Douyin trending list](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.trends.list` | $0.003 |
| [Douyin video search](https://feedmcp.com/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.videos.search` | $0.03 |
| [Douyin comment replies](https://feedmcp.com/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.videos.comments.replies.list` | $0.003 |
| [Douyin account search](https://feedmcp.com/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.users.search` | $0.003 |
| [Douyin account to Xingtu ID](https://feedmcp.com/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.xingtu.creators.lookup` | $0.003 |
| [Xingtu creator search](https://feedmcp.com/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.xingtu.creators.search` | $0.006 |
| [Xingtu creator profile](https://feedmcp.com/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.xingtu.creators.get` | $0.006 ($0.07 on automatic fallback) |
| [Xingtu creator rates](https://feedmcp.com/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.xingtu.creators.rates.get` | $0.06 |
| [Xingtu creator follower profile](https://feedmcp.com/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.xingtu.creators.followers.get` | $0.006 |
| [Xingtu creator viewer profile](https://feedmcp.com/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.xingtu.creators.audience.get` | $0.006 |
| [Xingtu creator performance](https://feedmcp.com/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.xingtu.creators.metrics` | $0.006 ($0.15 on automatic fallback) |
| [Xingtu creator cost estimate](https://feedmcp.com/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.xingtu.creators.costs.get` | $0.01 |
| [Xingtu creator content mix](https://feedmcp.com/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.xingtu.creators.content_mix.get` | $0.006 |
| [Xingtu creator videos](https://feedmcp.com/apis/douyin/xingtu/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.xingtu.creators.videos.list` | $0.006 |
| [Xingtu similar creators](https://feedmcp.com/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.xingtu.creators.similar.list` | $0.003 |
| [Xingtu video report](https://feedmcp.com/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.xingtu.videos.report.get` | $0.006 |
| [Douyin keyword index](https://feedmcp.com/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.index.keywords.history` | $0.01 |
| [Douyin related keywords](https://feedmcp.com/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.index.keywords.related` | $0.003 |
| [Douyin keyword audience](https://feedmcp.com/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.index.keywords.audience.get` | $0.003 |
| [Douyin live topics](https://feedmcp.com/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.index.trends.list` | $0.003 |
| [Douyin high-index videos](https://feedmcp.com/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.index.videos.search` | $0.003 |
| [Douyin creator core figures](https://feedmcp.com/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.index.creators.metrics` | $0.003 |
| [Douyin creator audience (Ocean Engine)](https://feedmcp.com/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.index.creators.audience.get` | $0.003 |
| [Douyin creator top videos](https://feedmcp.com/apis/douyin/index/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.index.creators.videos.list` | $0.003 |
| [Douyin account daily figures](https://feedmcp.com/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.users.history` | $0.003 |
| [Douyin shop product](https://feedmcp.com/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.shop.products.get` | $0.025 |
| [Douyin shop product search](https://feedmcp.com/apis/douyin/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `douyin.shop.products.search` | $0.0124 |

### Kuaishou

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Kuaishou video search](https://feedmcp.com/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `kuaishou.videos.search` | $0.03 |
| [Kuaishou video](https://feedmcp.com/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `kuaishou.videos.get` | $0.003 |
| [Kuaishou video comments](https://feedmcp.com/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `kuaishou.videos.comments.list` | $0.003 |
| [Kuaishou profile](https://feedmcp.com/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `kuaishou.users.get` | $0.03 |
| [Kuaishou account videos](https://feedmcp.com/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `kuaishou.users.videos.list` | $0.03 |
| [Kuaishou trending](https://feedmcp.com/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `kuaishou.trends.list` | $0.003 |
| [Kuaishou Shop best sellers](https://feedmcp.com/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `kuaishou.shop.bestsellers.list` | $0.003 |
| [Kuaishou comment replies](https://feedmcp.com/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `kuaishou.videos.comments.replies.list` | $0.003 |
| [Kuaishou account search](https://feedmcp.com/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `kuaishou.users.search` | $0.03 |

### WeChat Official Accounts

| Endpoint | ID | Per call |
| --- | --- | --- |
| [WeChat article full text](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat_mp.articles.get` | $0.03 ($0.05 / $0.06 / $0.08 on automatic fallback) |
| [WeChat article reads and engagement](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat_mp.articles.stats` | $0.03 ($0.05 on automatic fallback) |
| [WeChat article comments](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat_mp.articles.comments.list` | $0.03 |
| [WeChat Official Account profile](https://feedmcp.com/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat_mp.accounts.get` | $0.03 |
| [WeChat Official Account articles](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat_mp.accounts.articles.list` | $0.03 ($0.06 on automatic fallback) |
| [WeChat article comment replies](https://feedmcp.com/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat_mp.articles.comments.replies.list` | $0.03 |
| [WeChat article search](https://feedmcp.com/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat_mp.articles.search` | $0.03 ($0.11 on automatic fallback) |
| [WeChat account owner](https://feedmcp.com/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat_mp.accounts.owner.get` | $0.22 |

### WeChat Channels

| Endpoint | ID | Per call |
| --- | --- | --- |
| [WeChat Channels profile](https://feedmcp.com/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat_channels.users.get` | $0.03 |
| [WeChat Channels account videos](https://feedmcp.com/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat_channels.users.videos.list` | $0.03 |
| [WeChat Channels video](https://feedmcp.com/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat_channels.videos.get` | $0.03 |
| [WeChat Channels video comments](https://feedmcp.com/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat_channels.videos.comments.list` | $0.03 |
| [WeChat Channels video search](https://feedmcp.com/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat_channels.videos.search` | $0.03 ($0.11 on automatic fallback) |
| [WeChat Channels comment replies](https://feedmcp.com/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat_channels.videos.comments.replies.list` | $0.025 |
| [WeChat Channels live replays](https://feedmcp.com/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat_channels.users.live_replays.list` | $0.09 |

### WeChat Search

| Endpoint | ID | Per call |
| --- | --- | --- |
| [WeChat account search](https://feedmcp.com/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat.accounts.search` | $0.03 ($0.05 on automatic fallback) |
| [WeChat Index](https://feedmcp.com/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat.index.history` | $0.22 |
| [WeChat Search suggestions](https://feedmcp.com/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `wechat.keywords.related` | $0.22 |

### Weibo

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Weibo trending searches](https://feedmcp.com/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `weibo.trends.list` | $0.003 |
| [Weibo post](https://feedmcp.com/apis/weibo/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `weibo.posts.get` | $0.003 |
| [Weibo post comments](https://feedmcp.com/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `weibo.posts.comments.list` | $0.003 |
| [Weibo user profile](https://feedmcp.com/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `weibo.users.get` | $0.003 |
| [Weibo user posts](https://feedmcp.com/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `weibo.users.posts.list` | $0.003 |
| [Weibo realtime search](https://feedmcp.com/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `weibo.posts.search` | $0.003 |
| [Weibo comment replies](https://feedmcp.com/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `weibo.comments.replies.list` | $0.003 |
| [Weibo account search](https://feedmcp.com/apis/weibo/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `weibo.users.search` | $0.003 |

### Zhihu

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Zhihu search](https://feedmcp.com/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `zhihu.posts.search` | $0.003 |
| [Zhihu hot list](https://feedmcp.com/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `zhihu.trends.list` | $0.003 |
| [Zhihu question](https://feedmcp.com/apis/zhihu/questions/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `zhihu.questions.get` | $0.003 |
| [Zhihu question answers](https://feedmcp.com/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `zhihu.questions.answers.list` | $0.003 |
| [Zhihu answer](https://feedmcp.com/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `zhihu.answers.get` | $0.003 |
| [Zhihu answer comments](https://feedmcp.com/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `zhihu.answers.comments.list` | $0.003 |
| [Zhihu profile](https://feedmcp.com/apis/zhihu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `zhihu.users.get` | $0.003 |
| [Zhihu user answers](https://feedmcp.com/apis/zhihu/users/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `zhihu.users.answers.list` | $0.003 |
| [Zhihu comment replies](https://feedmcp.com/apis/zhihu/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `zhihu.comments.replies.list` | $0.003 |
| [Zhihu account search](https://feedmcp.com/apis/zhihu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `zhihu.users.search` | $0.003 |

### Bilibili

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Bilibili video](https://feedmcp.com/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `bilibili.videos.get` | $0.003 |
| [Bilibili video comments](https://feedmcp.com/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `bilibili.videos.comments.list` | $0.003 |
| [Bilibili uploader profile](https://feedmcp.com/apis/bilibili/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `bilibili.users.get` | $0.003 |
| [Bilibili uploader videos](https://feedmcp.com/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `bilibili.users.videos.list` | $0.003 |
| [Bilibili video search](https://feedmcp.com/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `bilibili.videos.search` | $0.003 |
| [Bilibili trending searches](https://feedmcp.com/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `bilibili.trends.list` | $0.003 |
| [Bilibili comment replies](https://feedmcp.com/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `bilibili.videos.comments.replies.list` | $0.003 |
| [Bilibili account search](https://feedmcp.com/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `bilibili.users.search` | $0.003 |

### JD.com

| Endpoint | ID | Per call |
| --- | --- | --- |
| [JD.com product search](https://feedmcp.com/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `jd.products.search` | $0.03 |
| [JD.com product](https://feedmcp.com/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `jd.products.get` | $0.01 |
| [JD.com product variants](https://feedmcp.com/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `jd.products.skus.list` | $0.0038 per item ($0.0038–0.076 a call) |
| [JD.com product reviews](https://feedmcp.com/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `jd.products.reviews.list` | $0.025 |
| [JD.com shop products](https://feedmcp.com/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `jd.shops.products.list` | $0.0079 |
| [JD.com product description images](https://feedmcp.com/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `jd.products.images.get` | $0.025 |

### Taobao

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Taobao product search](https://feedmcp.com/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `taobao.products.search` | $0.0209 |
| [Taobao product](https://feedmcp.com/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `taobao.products.get` | $0.007 |

### 1688

| Endpoint | ID | Per call |
| --- | --- | --- |
| [1688 product search](https://feedmcp.com/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `alibaba1688.products.search` | $0.01 |
| [1688 product](https://feedmcp.com/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `alibaba1688.products.get` | $0.01 |
| [1688 product reviews](https://feedmcp.com/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `alibaba1688.products.reviews.list` | $0.025 |
| [1688 image search](https://feedmcp.com/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `alibaba1688.products.image.search` | $0.025 |
| [1688 shop](https://feedmcp.com/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `alibaba1688.shops.get` | $0.006 |
| [1688 shop products](https://feedmcp.com/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `alibaba1688.shops.products.list` | $0.025 |
| [1688 factory search](https://feedmcp.com/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `alibaba1688.factories.search` | $0.025 |
| [1688 factory products](https://feedmcp.com/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `alibaba1688.factories.products.list` | $0.0079 |
| [1688 factory profile](https://feedmcp.com/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `alibaba1688.factories.get` | $0.006 |

### Pinduoduo

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Pinduoduo product search](https://feedmcp.com/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `pinduoduo.products.search` | $0.025 |
| [Pinduoduo subsidy check](https://feedmcp.com/apis/pinduoduo/products/subsidy/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `pinduoduo.products.subsidy.list` | $0.0093 |
| [Pinduoduo shop products](https://feedmcp.com/apis/pinduoduo/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `pinduoduo.shops.products.list` | $0.025 |

### Xianyu (Goofish)

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Xianyu listing search](https://feedmcp.com/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xianyu.products.search` | $0.025 |
| [Xianyu listing](https://feedmcp.com/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xianyu.products.get` | $0.025 |
| [Xianyu seller listings](https://feedmcp.com/apis/xianyu/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xianyu.sellers.products.list` | $0.003 |
| [Xianyu trending searches](https://feedmcp.com/apis/xianyu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `xianyu.trends.list` | $0.003 |

### Dewu (POIZON)

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Dewu (POIZON) search](https://feedmcp.com/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `dewu.products.search` | $0.0159 |
| [Dewu (POIZON) price by size](https://feedmcp.com/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `dewu.products.sizes.get` | $0.003 |
| [Dewu (POIZON) product price](https://feedmcp.com/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `dewu.products.get` | $0.025 |

### Amazon

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Amazon search](https://feedmcp.com/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `amazon.products.search` | $0.01 |
| [Amazon product](https://feedmcp.com/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `amazon.products.get` | $0.006 |
| [Amazon price history](https://feedmcp.com/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `amazon.products.price_history.get` | $0.025 |
| [Amazon offers](https://feedmcp.com/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `amazon.products.offers.list` | $0.025 |
| [Amazon product stock](https://feedmcp.com/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `amazon.products.stock.get` | $0.0087 |
| [Amazon seller products](https://feedmcp.com/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `amazon.sellers.products.list` | $0.003 |
| [Amazon product reviews](https://feedmcp.com/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `amazon.products.reviews.list` | $0.006 |
| [Amazon best sellers](https://feedmcp.com/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `amazon.bestsellers.list` | $0.006 |
| [Amazon category products](https://feedmcp.com/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `amazon.categories.products.list` | $0.03 |

### eBay

| Endpoint | ID | Per call |
| --- | --- | --- |
| [eBay search](https://feedmcp.com/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ebay.products.search` | $0.006 |
| [eBay sold listings](https://feedmcp.com/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ebay.products.sold.search` | $0.006 |
| [eBay item](https://feedmcp.com/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ebay.products.get` | $0.003 |

### Etsy

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Etsy search](https://feedmcp.com/apis/etsy/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `etsy.products.search` | $0.006 |
| [Etsy listing](https://feedmcp.com/apis/etsy/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `etsy.products.get` | $0.006 |
| [Etsy shop listings](https://feedmcp.com/apis/etsy/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `etsy.shops.products.list` | $0.003 |

### Temu

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Temu search](https://feedmcp.com/apis/temu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `temu.products.search` | $0.006 |
| [Temu product](https://feedmcp.com/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `temu.products.get` | $0.01 |

### Shopee

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Shopee search](https://feedmcp.com/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `shopee.products.search` | $0.0099 |
| [Shopee product content](https://feedmcp.com/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `shopee.products.get` | $0.003 |
| [Shopee product reviews](https://feedmcp.com/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `shopee.products.reviews.list` | $0.0203 |

### AliExpress

| Endpoint | ID | Per call |
| --- | --- | --- |
| [AliExpress search](https://feedmcp.com/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `aliexpress.products.search` | $0.006 |
| [AliExpress product](https://feedmcp.com/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `aliexpress.products.get` | $0.006 |
| [AliExpress product reviews](https://feedmcp.com/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `aliexpress.products.reviews.list` | $0.006 |

### Walmart

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Walmart search](https://feedmcp.com/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `walmart.products.search` | $0.006 |
| [Walmart product](https://feedmcp.com/apis/walmart/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `walmart.products.get` | $0.003 |
| [Walmart category products](https://feedmcp.com/apis/walmart/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `walmart.categories.products.list` | $0.003 |
| [Walmart product reviews](https://feedmcp.com/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `walmart.products.reviews.list` | $0.006 |

### Alibaba.com

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Alibaba.com search](https://feedmcp.com/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `alibaba.products.search` | $0.006 |
| [Alibaba.com product](https://feedmcp.com/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `alibaba.products.get` | $0.003 |

### Google Shopping

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Google Shopping search](https://feedmcp.com/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google_shopping.products.search` | $0.003 |
| [Google Shopping offers](https://feedmcp.com/apis/google_shopping/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google_shopping.products.offers.list` | $0.003 |
| [Google Shopping product reviews](https://feedmcp.com/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google_shopping.products.reviews.list` | $0.003 |
| [Google Shopping price history](https://feedmcp.com/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google_shopping.products.price_history.get` | $0.003 |

### Shopify

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Shopify store products](https://feedmcp.com/apis/shopify/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `shopify.shops.products.list` | $0.003 |

### Google Search

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Google search results](https://feedmcp.com/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google_search.results.search` | $0.003 |
| [Google related questions and searches](https://feedmcp.com/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google_search.keywords.related.list` | $0.003 |
| [Google keyword search volume in bulk](https://feedmcp.com/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google_search.keywords.volume.list` | $0.2511 |

### Google Trends

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Google Trends interest over time](https://feedmcp.com/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google_trends.keywords.history.get` | $0.0062 |
| [Google Trends comparison](https://feedmcp.com/apis/google_trends/keywords/compare/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google_trends.keywords.compare.list` | $0.0062 |
| [Google autocomplete suggestions](https://feedmcp.com/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google_trends.suggestions.list` | $0.003 |
| [Google trending searches](https://feedmcp.com/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google_trends.trending.list` | $0.003 |
| [Google Trends interest by region](https://feedmcp.com/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google_trends.keywords.regions.list` | $0.003 |
| [Google Trends related queries](https://feedmcp.com/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `google_trends.keywords.related.list` | $0.003 |

### Similarweb

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Similarweb website traffic](https://feedmcp.com/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `similarweb.sites.get` | $0.006 |
| [Similarweb similar sites](https://feedmcp.com/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `similarweb.sites.similar.list` | $0.003 |
| [Similarweb website audience](https://feedmcp.com/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `similarweb.sites.audience.get` | $0.006 |

### Ahrefs

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Ahrefs website overview](https://feedmcp.com/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ahrefs.domains.get` | $0.0116 |
| [Ahrefs backlinks](https://feedmcp.com/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ahrefs.domains.backlinks.list` | $0.0233 |
| [Ahrefs keyword difficulty](https://feedmcp.com/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ahrefs.keywords.get` | $0.0124 |
| [Ahrefs keyword ideas](https://feedmcp.com/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ahrefs.keywords.related.list` | $0.0086 |

### Semrush

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Semrush website overview](https://feedmcp.com/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `semrush.domains.get` | $0.0124 |
| [Semrush keyword overview](https://feedmcp.com/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `semrush.keywords.get` | $0.0124 |

### SEO Keywords & Backlinks

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Keywords a website ranks for](https://feedmcp.com/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `seo.domains.keywords.list` | $0.1008 |
| [Top pages of a website](https://feedmcp.com/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `seo.domains.pages.list` | $0.0698 |
| [Organic competitors of a website](https://feedmcp.com/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `seo.domains.competitors.list` | $0.0465 |
| [Keyword gap with a competitor](https://feedmcp.com/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `seo.domains.keyword_gap.list` | $0.0543 |
| [Backlinks in detail](https://feedmcp.com/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `seo.domains.backlinks.list` | $0.0775 |
| [Referring domains of a website](https://feedmcp.com/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `seo.domains.referring_domains.list` | $0.062 |
| [Anchor text of a website](https://feedmcp.com/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `seo.domains.anchors.list` | $0.062 |
| [Keyword volume and difficulty in bulk](https://feedmcp.com/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `seo.keywords.metrics.list` | $0.0698 |
| [Long-tail keyword suggestions](https://feedmcp.com/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `seo.keywords.suggestions.list` | $0.0698 |
| [AI prompt volume](https://feedmcp.com/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `seo.keywords.ai_volume.list` | $0.0558 |

### Web Page Checks

| Endpoint | ID | Per call |
| --- | --- | --- |
| [Web page SEO audit](https://feedmcp.com/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `web.pages.audit.get` | $0.003 |
| [Web page speed test](https://feedmcp.com/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `web.pages.speed.get` | $0.0155 |

### AI answers (GEO)

| Endpoint | ID | Per call |
| --- | --- | --- |
| [ChatGPT answer and sources](https://feedmcp.com/apis/ai_answers/chatgpt/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ai_answers.chatgpt.get` | $0.006 |
| [Google AI Overview answer and sources](https://feedmcp.com/apis/ai_answers/google_ai_overview/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ai_answers.google_ai_overview.get` | $0.006 |
| [Google AI Mode answer and sources](https://feedmcp.com/apis/ai_answers/google_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ai_answers.google_ai_mode.get` | $0.006 |
| [Gemini answer and sources](https://feedmcp.com/apis/ai_answers/gemini/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ai_answers.gemini.get` | $0.006 |
| [Perplexity answer and sources](https://feedmcp.com/apis/ai_answers/perplexity/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ai_answers.perplexity.get` | $0.006 |
| [Copilot answer and sources](https://feedmcp.com/apis/ai_answers/copilot/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ai_answers.copilot.get` | $0.006 |
| [Bing AI Mode answer and sources](https://feedmcp.com/apis/ai_answers/bing_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ai_answers.bing_ai_mode.get` | $0.003 |
| [Claude answer and sources](https://feedmcp.com/apis/ai_answers/claude/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ai_answers.claude.get` | $0.0145 |
| [Grok answer and sources](https://feedmcp.com/apis/ai_answers/grok/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ai_answers.grok.get` | $0.0081 |
| [Meta AI answer and sources](https://feedmcp.com/apis/ai_answers/meta_ai/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ai_answers.meta_ai.get` | $0.007 |
| [Doubao answer and sources](https://feedmcp.com/apis/ai_answers/doubao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ai_answers.doubao.get` | $0.0116 |
| [DeepSeek answer and sources](https://feedmcp.com/apis/ai_answers/deepseek/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ai_answers.deepseek.get` | $0.0355 |
| [Yuanbao answer and sources](https://feedmcp.com/apis/ai_answers/yuanbao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ai_answers.yuanbao.get` | $0.0355 |
| [Qwen answer and sources](https://feedmcp.com/apis/ai_answers/qwen/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `ai_answers.qwen.get` | $0.0116 |

Machine-readable: [prices.json](https://feedmcp.com/prices.json), or `GET https://api.feedmcp.com/v1/catalog/prices` (free, no key).

## Questions

### Is there a free trial?

Sign up for $0.10 credit without a card. At base rates this covers 33 calls at $0.003 or 3 calls at $0.03.

### Are failed calls charged?

No. Bad parameters, platform errors, timeouts and missing objects are all free; every answer says whether it was charged.

### Is there a subscription?

No. You pay per call; your balance never expires.

### How do I top up?

Top up instantly from the [console top-up page](https://feedmcp.com/console/top-up/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) starting at $10 (card, Alipay, Apple Pay, Google Pay; credited automatically within seconds; balance never expires). Larger top-ups from $25 get 5% extra, up to 20%, and your first top-up of $25+ gets another $5. Every $100 in net payments across orders, including past payments, earns another $5. For large enterprise top-ups or invoices, leave a note on the same page or write to support@feedmcp.com.

### Do larger top-ups get a discount?

Yes, as extra credit at the same prices: top-ups from $25 get 5% extra, up to 20%, and your first top-up of $25+ gets another $5. Every $100 in net payments across orders, including past payments, earns another $5. Bonus credit never expires and works on every endpoint.

### How do I cap my spend?

Each API key can have a spend cap, and `X-Max-Price` refuses any single call that would cost more.

### Will prices change?

Check the current price on this page or in the API catalog before a call, and set a per-call price limit.

## Popular cost comparisons

- [Official Social Media API Pricing, Free Quotas & Limits (2026): 8 Platforms Compared](https://feedmcp.com/official-api-pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [X (Twitter) API Pricing (2026): Official $200/mo Basic vs FeedMCP $0.003 Pay-Per-Use](https://feedmcp.com/compare/x-twitter-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Xiaohongshu (RedNote) API options compared: Official vs Scrapers vs SaaS vs FeedMCP](https://feedmcp.com/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Xiaohongshu (RedNote) API in Python (2026): No Cookies](https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Best social media data APIs & MCP servers (2026)](https://feedmcp.com/compare/best-social-media-data-apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)

---

HTML version: https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site

---

> Live page: [https://feedmcp.com/pricing/](https://feedmcp.com/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
