# FeedMCP Platforms & Pricing Overview

All 194 endpoints return one unified JSON envelope (`code`, `request_id`, `data`, `page`, `warnings`, `meta.billing`). Every price below is pay-per-call in USD; failed, timed-out, and not-found calls are free.

- Live machine-readable prices: `GET https://api.feedmcp.com/v1/catalog/prices` (free, no key) or `https://feedmcp.com/prices.json`
- Free natural-language search: `GET https://api.feedmcp.com/v1/catalog/search?q=tiktok+comments`
- Live platform status: `GET https://api.feedmcp.com/v1/catalog/status`

## Global Platforms
- **TikTok** (15 endpoints, `$0.003–$0.006`): video search/get/comments/replies/transcript, users, trends, TikTok Ads Library, TikTok Shop products & reviews.
- **YouTube** (8 endpoints, `$0.003–$0.006`): video search/get/comments/replies/transcript, channels & channel videos.
- **Instagram** (9 endpoints, `$0.003–$0.006`): profiles, posts, Reels search, hashtags, comments/replies, transcripts.
- **X (Twitter)** (21 endpoints, `$0.0005/item–$0.01/call`): search (`$0.01`), posts, replies, followers/following, retweeters, communities, lists, full X Articles (`$0.003`), trends (`$0.01`), full threads (`$0.0005/item`), quotes (`$0.0005/item`), mentions (`$0.0005/item`), user search (`$0.0006/item`), transcripts (`$0.006`).
- **Threads** (5 endpoints, `$0.006`): search, posts, replies, profiles, user posts.
- **Telegram** (3 endpoints, `$0.003`): public channels, channel message history, single posts.
- **Reddit** (6 endpoints, `$0.006`): post search, subreddit feeds, posts, comments, subreddit info, transcripts.
- **LinkedIn** (8 endpoints, `$0.006`): post search, posts, profiles, company pages & posts, LinkedIn Ad Library, transcripts.
- **Facebook** (5 endpoints, `$0.006`): public pages, page posts, posts, comments, video transcripts.
- **Pinterest** (3 endpoints, `$0.006`): pin search, pin details, board pins.
- **Meta Ad Library** (5 endpoints, `$0.006`): ad search, advertiser search, advertiser ads, ad details, video ad transcripts.
- **Google Ads Transparency** (3 endpoints, `$0.006`): advertiser search, advertiser ads, ad details.

## Chinese Platforms
- **Xiaohongshu / RedNote** (22 endpoints, `$0.03–$0.06`): notes, comments/replies, users (`$0.03`), note search (`$0.04`) + 15 PGY creator & keyword analytics endpoints (`$0.06`).
- **Douyin** (29 endpoints, `$0.003–$0.06`): videos, comments/replies, trends (`$0.003`), video search (`$0.03`), 12 Xingtu creator endpoints (`$0.003–$0.06`), 8 Ocean Engine index endpoints (`$0.003–$0.01`).
- **Kuaishou** (8 endpoints, `$0.003–$0.03`): videos, comments/replies, trends (`$0.003`), search & users (`$0.03`).
- **WeChat Official Accounts** (8 endpoints, `$0.03–$0.22`): articles, reads/likes/shares stats, comments/replies, account article lists, search (`$0.03`), verified corporate owners (`$0.22`).
- **WeChat Channels** (7 endpoints, `$0.025–$0.09`): profiles, videos, search, comments (`$0.03`), comment replies (`$0.025`), live replays (`$0.09`).
- **WeChat Search** (3 endpoints, `$0.03–$0.22`): account search (`$0.03`), WeChat Index (`$0.22`), search suggestions (`$0.22`).
- **Weibo** (8 endpoints, `$0.003`): trends, posts, comments/replies, users, search.
- **Zhihu** (10 endpoints, `$0.003`): hot list, search, questions, answers, comments/replies, users.
- **Bilibili** (8 endpoints, `$0.003`): videos, comments/replies, creators, uploads, trends, search.
