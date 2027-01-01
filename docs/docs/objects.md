---
title: "Objects | FeedMCP docs"
description: "Fields of posts, comments, accounts, trends, ads, products and article stats, the same on every platform."
canonical: "https://feedmcp.com/docs/objects/"
---
[Docs](../docs.md)


# Objects

Whatever the platform, the same kind of data has the same fields. Fields a platform does not have are `null`.

## Post <code>post</code>

Returned by: [`xiaohongshu.notes.get`](https://feedmcp.com/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.users.notes.list`](https://feedmcp.com/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.notes.search`](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.videos.get`](https://feedmcp.com/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.users.videos.list`](https://feedmcp.com/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.videos.search`](https://feedmcp.com/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat_mp.articles.get`](https://feedmcp.com/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat_mp.accounts.articles.list`](https://feedmcp.com/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`weibo.posts.get`](https://feedmcp.com/apis/weibo/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`weibo.users.posts.list`](https://feedmcp.com/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`weibo.posts.search`](https://feedmcp.com/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`bilibili.videos.get`](https://feedmcp.com/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`bilibili.users.videos.list`](https://feedmcp.com/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`bilibili.videos.search`](https://feedmcp.com/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.videos.search`](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.videos.get`](https://feedmcp.com/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.users.videos.list`](https://feedmcp.com/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`youtube.videos.search`](https://feedmcp.com/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`youtube.videos.get`](https://feedmcp.com/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`youtube.channels.videos.list`](https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`instagram.users.posts.list`](https://feedmcp.com/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`instagram.posts.get`](https://feedmcp.com/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`instagram.hashtags.posts.list`](https://feedmcp.com/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`instagram.reels.search`](https://feedmcp.com/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.posts.search`](https://feedmcp.com/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.posts.get`](https://feedmcp.com/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.users.posts.list`](https://feedmcp.com/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`threads.posts.search`](https://feedmcp.com/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`threads.posts.get`](https://feedmcp.com/apis/threads/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`threads.users.posts.list`](https://feedmcp.com/apis/threads/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`telegram.channels.posts.list`](https://feedmcp.com/apis/telegram/channels/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`telegram.posts.get`](https://feedmcp.com/apis/telegram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`reddit.posts.search`](https://feedmcp.com/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`reddit.subreddits.posts.list`](https://feedmcp.com/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`reddit.posts.get`](https://feedmcp.com/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`linkedin.posts.search`](https://feedmcp.com/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`linkedin.posts.get`](https://feedmcp.com/apis/linkedin/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`linkedin.companies.posts.list`](https://feedmcp.com/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`facebook.pages.posts.list`](https://feedmcp.com/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`facebook.posts.get`](https://feedmcp.com/apis/facebook/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`pinterest.pins.search`](https://feedmcp.com/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`pinterest.pins.get`](https://feedmcp.com/apis/pinterest/pins/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`pinterest.boards.pins.list`](https://feedmcp.com/apis/pinterest/boards/pins/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`kuaishou.videos.search`](https://feedmcp.com/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`kuaishou.videos.get`](https://feedmcp.com/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`kuaishou.users.videos.list`](https://feedmcp.com/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat_channels.users.videos.list`](https://feedmcp.com/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat_channels.videos.get`](https://feedmcp.com/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`zhihu.posts.search`](https://feedmcp.com/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`zhihu.questions.get`](https://feedmcp.com/apis/zhihu/questions/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`zhihu.questions.answers.list`](https://feedmcp.com/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`zhihu.answers.get`](https://feedmcp.com/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`zhihu.users.answers.list`](https://feedmcp.com/apis/zhihu/users/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.xingtu.creators.videos.list`](https://feedmcp.com/apis/douyin/xingtu/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.xingtu.videos.report.get`](https://feedmcp.com/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.pgy.creators.notes.list`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.pgy.notes.get`](https://feedmcp.com/apis/xiaohongshu/pgy/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.pgy.notes.trending`](https://feedmcp.com/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.index.videos.search`](https://feedmcp.com/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.index.creators.videos.list`](https://feedmcp.com/apis/douyin/index/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat_mp.articles.search`](https://feedmcp.com/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat_channels.videos.search`](https://feedmcp.com/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat_channels.users.live_replays.list`](https://feedmcp.com/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.communities.posts.list`](https://feedmcp.com/apis/x/communities/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.lists.posts.list`](https://feedmcp.com/apis/x/lists/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.posts.quotes.list`](https://feedmcp.com/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.users.mentions.list`](https://feedmcp.com/apis/x/users/mentions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.posts.thread.list`](https://feedmcp.com/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.posts.article.get`](https://feedmcp.com/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | The platform ID, which the platform's detail endpoint takes: TikTok or Douyin video ID, YouTube video ID, Instagram or Threads code, X post ID, Telegram "channel/number", Reddit short ID, LinkedIn activity number, Pinterest pin number, Kuaishou 3x… video ID, WeChat Channels object ID, Zhihu answer, question or article ID, Xiaohongshu note ID, BV ID, Weibo ID or article ID |
| `platform` | string | Platform: tiktok, youtube, instagram, x, threads, telegram, reddit, linkedin, facebook, pinterest, xiaohongshu, douyin, kuaishou, wechat_mp, wechat_channels, weibo, zhihu or bilibili |
| `type` | string | video, note, article, post (Weibo, X, Threads, Telegram, Reddit, LinkedIn, Facebook, Pinterest, Instagram photos), question or answer (Zhihu) |
| `url` | string | Link to the original |
| `title` | string \| null | Title (YouTube, Reddit, Pinterest, Bilibili, Xiaohongshu and WeChat; for a Zhihu answer, its question; null elsewhere) |
| `text` | string \| null | Body text or caption |
| `created_at` | string \| null | Published at, ISO 8601, UTC |
| `author.id` | string \| null | Author ID; pass it straight to that platform's account endpoints |
| `author.name` | string \| null | Author name |
| `metrics.views` | number \| null | Views or plays (null when the platform hides it) |
| `metrics.likes` | number \| null | Likes (score on Reddit, total reactions on Facebook) |
| `metrics.comments` | number \| null | Comments |
| `metrics.shares` | number \| null | Shares or reposts (reposts on X) |
| `metrics.quotes` | number \| null | Quotes (X and Threads) |
| `metrics.reactions` | number \| null | Total reactions (Telegram only) |
| `metrics.answers` | number \| null | Answers (Zhihu questions only) |
| `metrics.upvote_ratio` | number \| null | Upvote ratio from 0 to 1 (Reddit only) |
| `metrics.repins` | number \| null | Repins (Pinterest only) |
| `metrics.favorites` | number \| null | Saves (bookmarks on X, saves on Pinterest) |
| `cover` | string \| null | Cover image URL |
| `duration_seconds` | number \| null | Video length in seconds |
| `tags` | string[] | Hashtags (the flair on Reddit) |
| `community` | string \| null | Subreddit (Reddit only) |
| `link` | string \| null | The page a pin links to (Pinterest only) |

## Comment <code>comment</code>

Returned by: [`xiaohongshu.notes.comments.list`](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.videos.comments.list`](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat_mp.articles.comments.list`](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`weibo.posts.comments.list`](https://feedmcp.com/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`bilibili.videos.comments.list`](https://feedmcp.com/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.videos.comments.list`](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.shop.products.reviews.list`](https://feedmcp.com/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`youtube.videos.comments.list`](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`instagram.posts.comments.list`](https://feedmcp.com/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.posts.replies.list`](https://feedmcp.com/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`threads.posts.replies.list`](https://feedmcp.com/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`reddit.posts.comments.list`](https://feedmcp.com/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`facebook.posts.comments.list`](https://feedmcp.com/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`kuaishou.videos.comments.list`](https://feedmcp.com/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat_channels.videos.comments.list`](https://feedmcp.com/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`zhihu.answers.comments.list`](https://feedmcp.com/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.videos.comments.replies.list`](https://feedmcp.com/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.videos.comments.replies.list`](https://feedmcp.com/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.notes.comments.replies.list`](https://feedmcp.com/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`kuaishou.videos.comments.replies.list`](https://feedmcp.com/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`zhihu.comments.replies.list`](https://feedmcp.com/apis/zhihu/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`weibo.comments.replies.list`](https://feedmcp.com/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`instagram.posts.comments.replies.list`](https://feedmcp.com/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`bilibili.videos.comments.replies.list`](https://feedmcp.com/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat_mp.articles.comments.replies.list`](https://feedmcp.com/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`youtube.videos.comments.replies.list`](https://feedmcp.com/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat_channels.videos.comments.replies.list`](https://feedmcp.com/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.shop.products.reviews.list`](https://feedmcp.com/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`jd.products.reviews.list`](https://feedmcp.com/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`alibaba1688.products.reviews.list`](https://feedmcp.com/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`amazon.products.reviews.list`](https://feedmcp.com/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`shopee.products.reviews.list`](https://feedmcp.com/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`aliexpress.products.reviews.list`](https://feedmcp.com/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`walmart.products.reviews.list`](https://feedmcp.com/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`google_shopping.products.reviews.list`](https://feedmcp.com/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Comment ID |
| `platform` | string | Platform |
| `text` | string \| null | Comment text |
| `created_at` | string \| null | Posted at, ISO 8601, UTC |
| `author.id` | string \| null | Commenter ID (none for WeChat comments) |
| `author.name` | string \| null | Commenter name |
| `likes` | number \| null | Likes (score on Reddit, reactions on Facebook) |
| `reply_count` | number \| null | Replies |
| `replies_token` | string \| null | Token for this comment’s replies (YouTube only; pass it to the replies endpoint) |
| `rating` | number \| null | Stars, 1–5 (product reviews only) |
| `variant` | string \| null | Variant bought (product reviews only) |
| `images` | string[] | Buyer photos (product reviews only) |
| `verified_purchase` | boolean \| null | Verified purchase (TikTok Shop, Amazon, Walmart and Shopee reviews) |
| `title` | string | Review title (Amazon, Walmart and Google Shopping) |
| `original_text` | string | The review as written; AliExpress only, when text is an English translation |
| `videos` | string[] | Buyer videos (JD.com and Shopee reviews, when there are any) |
| `location` | string | Reviewer's province or country (JD.com, 1688, Amazon and AliExpress) |
| `follow_up` | {text, created_at} | Follow-up review (JD.com and AliExpress, when the buyer wrote one) |
| `tags` | string[] | Impression tags the buyer picked, in Chinese (Xiaohongshu product reviews only) |
| `quantity` | number \| null | Units bought (1688 only) |
| `seller_reply` | string \| null | Seller's reply (1688 and Shopee, when the platform returns one) |
| `source` | string \| null | Site the review comes from (Google Shopping only) |

## Account <code>account</code>

Returned by: [`xiaohongshu.users.get`](https://feedmcp.com/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.users.get`](https://feedmcp.com/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat_mp.accounts.get`](https://feedmcp.com/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`weibo.users.get`](https://feedmcp.com/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`bilibili.users.get`](https://feedmcp.com/apis/bilibili/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.users.get`](https://feedmcp.com/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.shop.creators.get`](https://feedmcp.com/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`youtube.channels.get`](https://feedmcp.com/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`instagram.users.get`](https://feedmcp.com/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.users.get`](https://feedmcp.com/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`threads.users.get`](https://feedmcp.com/apis/threads/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`telegram.channels.get`](https://feedmcp.com/apis/telegram/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`reddit.subreddits.get`](https://feedmcp.com/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`linkedin.users.get`](https://feedmcp.com/apis/linkedin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`linkedin.companies.get`](https://feedmcp.com/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`facebook.pages.get`](https://feedmcp.com/apis/facebook/pages/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`meta.advertisers.search`](https://feedmcp.com/apis/meta/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`google.advertisers.search`](https://feedmcp.com/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`kuaishou.users.get`](https://feedmcp.com/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat_channels.users.get`](https://feedmcp.com/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`zhihu.users.get`](https://feedmcp.com/apis/zhihu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.users.search`](https://feedmcp.com/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.users.search`](https://feedmcp.com/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.users.search`](https://feedmcp.com/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`kuaishou.users.search`](https://feedmcp.com/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`zhihu.users.search`](https://feedmcp.com/apis/zhihu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`weibo.users.search`](https://feedmcp.com/apis/weibo/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`instagram.users.search`](https://feedmcp.com/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`youtube.channels.search`](https://feedmcp.com/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`bilibili.users.search`](https://feedmcp.com/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat.accounts.search`](https://feedmcp.com/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat_mp.accounts.owner.get`](https://feedmcp.com/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.users.followers.list`](https://feedmcp.com/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.users.following.list`](https://feedmcp.com/apis/x/users/following/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.posts.retweeters.list`](https://feedmcp.com/apis/x/posts/retweeters/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.communities.get`](https://feedmcp.com/apis/x/communities/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.communities.members.list`](https://feedmcp.com/apis/x/communities/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.lists.members.list`](https://feedmcp.com/apis/x/lists/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.lists.followers.list`](https://feedmcp.com/apis/x/lists/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.users.search`](https://feedmcp.com/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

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
| `metrics.products` | number \| null | Products in the showcase (TikTok Shop creators only) |
| `metrics.sold` | number \| null | Units sold in total (TikTok Shop creators only) |
| `metrics.avg_views` | number \| null | Average views (TikTok Shop creators only) |
| `categories` | string[] | Categories the creator sells in (TikTok Shop creators only) |
| `private` | boolean \| null | Private account (Instagram account search only) |
| `owner` | object \| null | The registered owner: name, country, registered_at, verified_at and third_party_services (account owner endpoint only) |
| `metrics.ads` | number \| null | Roughly how many ads (Google advertisers only) |
| `metrics.instagram_followers` | number \| null | Followers of the linked Instagram (Meta advertisers only) |
| `location` | string \| null | Location (LinkedIn and Facebook) |
| `category` | string \| null | Category: Facebook page category, LinkedIn industry, or WeChat account type (Official Account, service account, Channels or mini program) |
| `website` | string \| null | Website (LinkedIn companies and Facebook pages) |
| `experience` | object[] | LinkedIn: organizations shown publicly, with organization, location, start and end |
| `education` | object[] | LinkedIn: schools and organizations shown publicly, with school, start and end |

## Trend <code>trend</code>

Returned by: [`douyin.trends.list`](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`weibo.trends.list`](https://feedmcp.com/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`bilibili.trends.list`](https://feedmcp.com/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.trends.list`](https://feedmcp.com/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.trends.list`](https://feedmcp.com/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`kuaishou.trends.list`](https://feedmcp.com/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`zhihu.trends.list`](https://feedmcp.com/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.pgy.keywords.related`](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.index.keywords.related`](https://feedmcp.com/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.index.trends.list`](https://feedmcp.com/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat.keywords.related`](https://feedmcp.com/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xianyu.trends.list`](https://feedmcp.com/apis/xianyu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`google_search.keywords.related.list`](https://feedmcp.com/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`google_trends.suggestions.list`](https://feedmcp.com/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`google_trends.trending.list`](https://feedmcp.com/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`google_trends.keywords.related.list`](https://feedmcp.com/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `rank` | number | Rank; 0 means pinned |
| `platform` | string | Platform |
| `keyword` | string | Term |
| `heat` | number \| null | Heat (each platform counts its own way) |
| `label` | string \| null | Label, such as pinned or hot |
| `url` | string \| null | Search link on the platform |
| `growth_pct` | number \| null | Growth over the previous period of the same length, in percent (only when label is rising) |
| `breakout` | boolean | True for the sharpest rises, which Google calls Breakout |
| `started_at` | string \| null | When it started trending, ISO 8601, UTC |
| `news` | object[] | Related news: title, url and source |

## Website <code>site</code>

Returned by: [`similarweb.sites.get`](https://feedmcp.com/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`similarweb.sites.similar.list`](https://feedmcp.com/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ahrefs.domains.get`](https://feedmcp.com/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`semrush.domains.get`](https://feedmcp.com/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`seo.domains.competitors.list`](https://feedmcp.com/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`seo.domains.referring_domains.list`](https://feedmcp.com/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `rank` | number | Position: for similar sites 1 is the most similar; competitors and referring domains keep the order returned |
| `id` | string | Domain; pass it to the other website endpoints |
| `platform` | string | Where the figures come from: similarweb, ahrefs, semrush or seo |
| `url` | string | Link to the site |
| `name` | string \| null | Company or site name (null for similar sites) |
| `description` | string \| null | Description of the site |
| `category` | string \| null | Category, such as lifestyle/fashion_and_apparel |
| `similarity` | number \| null | How similar it is, 0–1 |
| `month` | string \| null | Month the figures are for, YYYY-MM |
| `country` | string \| null | Country the traffic and ranking figures are for |
| `metrics.monthly_visits` | number \| null | Visits in a month (estimate) |
| `metrics.bounce_rate` | number \| null | Bounce rate, 0–1: share of visits that see a single page |
| `metrics.pages_per_visit` | number \| null | Pages per visit |
| `metrics.avg_visit_seconds` | number \| null | Average visit in seconds |
| `metrics.global_rank` | number \| null | Global rank |
| `metrics.country_rank` | number \| null | Rank in the country with most of its visits |
| `metrics.category_rank` | number \| null | Rank in its category |
| `metrics.domain_rating` | number \| null | Ahrefs Domain Rating (DR), 0–100 |
| `metrics.authority_score` | number \| null | Semrush Authority Score, 0–100 |
| `metrics.monthly_traffic` | number \| null | Monthly organic search traffic (estimate) |
| `metrics.keywords` | number \| null | Keywords it ranks for on Google |
| `metrics.shared_keywords` | number \| null | Keywords both websites rank for |
| `metrics.average_position` | number \| null | Average position of this website on the shared keywords |
| `metrics.traffic_value_usd` | number \| null | What that organic traffic would cost in ads each month, in US dollars |
| `metrics.paid_traffic / paid_keywords / paid_traffic_cost_usd` | number \| null | Monthly search ad traffic, keywords bought and estimated spend in US dollars |
| `metrics.backlinks` | number \| null | Backlinks |
| `metrics.dofollow_backlinks / nofollow_backlinks` | number \| null | Dofollow and nofollow backlinks |
| `metrics.referring_domains` | number \| null | Websites that link to it |
| `metrics.ai_visibility` | number \| null | Visibility in AI answers, 0–100 |
| `metrics.referring_pages / nofollow_pages` | number \| null | Pages of this website that link to you, and how many are nofollow |
| `metrics.link_rank` | number \| null | Strength of these links, 0–1000 |
| `metrics.spam_score` | number \| null | Spam score, 0–100; higher is more suspicious |
| `first_seen_at` | string \| null | When its link was first seen, ISO 8601 |
| `top_country` | string \| null | Country that sends the most organic traffic |
| `top_rankings` | object[] | Keywords that bring the most traffic, up to 10: keyword, position, url, volume, monthly_traffic, difficulty, cpc_usd and intents |
| `top_countries` | {country, share}[] | Countries with the most visits and their share (0–1) |
| `traffic_sources` | {source, share}[] | Top three traffic sources, largest first: direct, organic, paid, referrals, social_organic, mail, gen_ai and so on. Usually only the share of the first is public; the others are null |
| `social_sources` | {name, share}[] | Share of each platform in its social traffic (0–1) |
| `top_keywords` | string[] | Search keywords that bring the most traffic |
| `similar_sites` | string[] | Domains of similar sites, up to 10 |
| `company` | object \| null | Company: name, founded, employees_min and employees_max, country and city |

## Keyword <code>keyword</code>

Returned by: [`google_search.keywords.volume.list`](https://feedmcp.com/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ahrefs.keywords.get`](https://feedmcp.com/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ahrefs.keywords.related.list`](https://feedmcp.com/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`semrush.keywords.get`](https://feedmcp.com/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`seo.domains.keywords.list`](https://feedmcp.com/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`seo.domains.keyword_gap.list`](https://feedmcp.com/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`seo.keywords.metrics.list`](https://feedmcp.com/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`seo.keywords.suggestions.list`](https://feedmcp.com/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`seo.keywords.ai_volume.list`](https://feedmcp.com/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `keyword` | string | The keyword |
| `platform` | string | Where the figures come from: ahrefs, semrush, google_search or seo |
| `country` | string \| null | Country the figures are for, a two-letter code |
| `type` | string | idea or question |
| `volume` | number \| null | Searches in a month; null when there is no figure |
| `volume_range` | string \| null | Monthly searches as a range, such as 1000+, 10000+ or <100 |
| `difficulty` | number \| null | Difficulty, 0–100; higher is harder to rank in the top 10 |
| `difficulty_level` | string \| null | Difficulty band: easy, medium, hard or super_hard; null without data |
| `cpc_usd` | number \| null | Cost per click of a search ad, in US dollars |
| `competition` | number \| null | How hard advertisers compete for it, 0–1 |
| `competition_level` | string \| null | How hard advertisers compete for it: low, medium or high |
| `bid_low_usd / bid_high_usd` | number \| null | Range of bids for an ad above the results, in US dollars |
| `intents` | string[] | Search intent: informational, navigational, commercial or transactional |
| `position` | number \| null | Organic position of the website you asked about; null when it does not rank |
| `absolute_position` | number \| null | Position counting ads, images and everything else |
| `url` | string \| null | The page that ranks |
| `monthly_traffic` | number \| null | Visits the keyword brings each month (estimate) |
| `competitor_position / competitor_url / competitor_traffic` | number \| string \| null | Position and ranking page of the competitor, and the visits the keyword brings it each month |
| `referring_domains_needed` | number \| null | About how many websites must link to a page for it to reach the top 10 |
| `referring_domains_median` | number \| null | Median number of websites linking to the pages that rank now |
| `monthly` | {month, volume}[] | Searches in each of the last 12 months, oldest first; month is YYYY-MM |
| `related_keywords / questions` | {keyword, volume, difficulty}[] | Related keywords and questions, up to 30 each, the most searched first |
| `updated_at` | string \| null | When the figures were updated, ISO 8601 |

## Backlink <code>backlink</code>

Returned by: [`ahrefs.domains.backlinks.list`](https://feedmcp.com/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`seo.domains.backlinks.list`](https://feedmcp.com/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `source_url / source_title` | string / string \| null | The page the link is on, and its title |
| `source_domain` | string \| null | Domain of the source |
| `target_url` | string \| null | The page it points to |
| `anchor` | string \| null | Anchor text; usually null for image links |
| `platform` | string | Where the data comes from: ahrefs or seo |
| `domain_rating` | number \| null | Domain Rating (DR) of the source site, 0–100 |
| `domain_rank / page_rank` | number \| null | Strength of the source site and the source page, 0–1000 |
| `links_from_domain` | number \| null | How many links that site gives in all; only one is listed |
| `dofollow` | boolean \| null | Whether the link is dofollow |
| `link_type` | string \| null | anchor, image, redirect, canonical or other |
| `spam_score` | number \| null | Spam score of the source page, 0–100; higher is more suspicious |
| `language / country` | string \| null | Language and country of the source page |
| `first_seen_at / last_seen_at` | string \| null | When the link was first and last seen, ISO 8601 |

## Anchor text <code>anchor</code>

Returned by: [`seo.domains.anchors.list`](https://feedmcp.com/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `anchor` | string \| null | The anchor text; null when there is none, mostly images |
| `type` | string \| null | text or no_text |
| `platform` | string | Always seo |
| `metrics.backlinks` | number \| null | Links that use it |
| `metrics.referring_domains / nofollow_domains` | number \| null | Websites that use it, and how many are nofollow |
| `metrics.link_rank` | number \| null | Strength of these links, 0–1000 |
| `metrics.spam_score` | number \| null | Spam score, 0–100; higher is more suspicious |
| `first_seen_at` | string \| null | When it was first seen, ISO 8601 |

## Page of a website <code>site_page</code>

Returned by: [`seo.domains.pages.list`](https://feedmcp.com/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `id / url` | string | Address of the page |
| `platform` | string | Always seo |
| `metrics.monthly_traffic` | number \| null | Estimated monthly visits from organic Google search |
| `metrics.traffic_value_usd` | number \| null | What that traffic would cost in ads each month, in US dollars |
| `metrics.keywords` | number \| null | Keywords the page ranks for |
| `metrics.keywords_top_3 / keywords_top_10` | number \| null | Keywords in the top 3 and the top 10 |
| `metrics.keywords_new / keywords_up / keywords_down` | number \| null | Keywords that are new, moved up or moved down |

## Search result <code>search_result</code>

Returned by: [`google_search.results.search`](https://feedmcp.com/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `position` | number | Organic position, counted on across pages |
| `url` | string | Link to the page |
| `title` | string \| null | Title |
| `snippet` | string \| null | Snippet |
| `site` | string \| null | Name of the site |
| `date` | string \| null | Date as Google shows it, such as Dec 8, 2026 or 4 weeks ago |
| `platform` | string | Always google_search |

## Interest over time <code>interest</code>

Returned by: [`google_trends.keywords.history.get`](https://feedmcp.com/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`google_trends.keywords.compare.list`](https://feedmcp.com/apis/google_trends/keywords/compare/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `keyword` | string | The keyword |
| `platform` | string | Always google_trends |
| `country` | string | Country or region |
| `time` | string | How far back, the same as the time you passed |
| `points` | {date, value}[] | The series, oldest first. value runs from 0 to 100, where 100 is the highest point of the period; when comparing, the highest of all the keywords |

## Page audit <code>page_audit</code>

Returned by: [`web.pages.audit.get`](https://feedmcp.com/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | The address that finally opened |
| `platform` | string | Always web |
| `url / final_url` | string | The address you passed and the one it ended on |
| `redirects` | {url, status}[] | Addresses it redirected through |
| `response_ms` | number | Milliseconds until the page started to arrive, measured from our servers |
| `html_bytes` | number | Size of the HTML in bytes |
| `indexable` | boolean \| null | Whether search engines may index it; null when robots.txt cannot be read |
| `issues` | object[] | Issues found, worst first: code, level (error, warning or notice), message, message_zh (Chinese) and count |
| `title / description` | string \| null | Title and meta description |
| `canonical` | string \| null | Canonical address |
| `lang` | string \| null | Language the page declares |
| `h1` | string[] | The h1 headings |
| `headings` | object | How many headings of each level, h1 to h6 |
| `word_count` | number | Words in the text; Chinese and Japanese are counted by character |
| `images` | {total, missing_alt} | Images, and how many have no alt text |
| `links` | {internal, external, nofollow} | Internal, external and nofollow links |
| `structured_data` | string[] | Types of structured data (JSON-LD), such as Product or FAQPage |
| `open_graph / twitter_card` | object / string \| null | Card details used when the link is shared |
| `hreflang` | {lang, url}[] | Addresses of other language versions |
| `robots_directives` | string[] | What the page tells search engines, such as index, follow |
| `robots_txt` | object \| null | found, sitemaps and crawlers, with allowed for each crawler on this page; null when it cannot be read |

## Page speed <code>page_speed</code>

Returned by: [`web.pages.speed.get`](https://feedmcp.com/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `status` | string | completed, or processing: still running and not charged yet; call again later with only task_id |
| `task_id` | string | Collects this result, valid for 24 hours. Collecting a result you already paid for is free |
| `retry_after_seconds` | number | Only when processing: how many seconds to wait before collecting |
| `id` | string | The address that finally opened |
| `platform` | string | Always web |
| `url / final_url` | string | The address you passed and the one it ended on |
| `device` | string | mobile or desktop |
| `tested_at` | string \| null | When it was tested, ISO 8601, UTC |
| `scores` | object | Scores from 0 to 100: performance, accessibility, best_practices and seo |
| `lab` | object | Timings in milliseconds: fcp_ms, lcp_ms, tbt_ms, speed_index_ms, interactive_ms and server_response_ms; cls measures layout shift, lower is better |
| `page_bytes` | number \| null | Total bytes the page downloads |
| `issues` | object[] | Audits the page fails, performance first: id, category (performance, accessibility, best_practices or seo), title, detail and score (0–100) |

## Ad <code>ad</code>

Returned by: [`tiktok.ads.search`](https://feedmcp.com/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.ads.get`](https://feedmcp.com/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`linkedin.ads.search`](https://feedmcp.com/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`linkedin.ads.get`](https://feedmcp.com/apis/linkedin/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`meta.ads.search`](https://feedmcp.com/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`meta.advertisers.ads.list`](https://feedmcp.com/apis/meta/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`meta.ads.get`](https://feedmcp.com/apis/meta/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`google.advertisers.ads.list`](https://feedmcp.com/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`google.ads.get`](https://feedmcp.com/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Ad ID, which the library's ad endpoint takes: the library ID on Meta, "AR…/CR…" on Google, a number on LinkedIn and TikTok |
| `platform` | string | Library: meta, google, linkedin or tiktok |
| `url` | string \| null | Link to the ad in the library |
| `advertiser.id` | string \| null | Advertiser ID: the Facebook page ID on Meta, the AR… ID on Google; pass it to that library's advertiser ads |
| `advertiser.name` | string \| null | Advertiser name |
| `format` | string \| null | Format, such as image, video, text, dpa (dynamic product ads) or Carousel Ad |
| `headline` | string \| null | Headline |
| `text` | string \| null | Body copy |
| `cta` | string \| null | Call-to-action text, such as Shop now |
| `landing_url` | string \| null | Landing page |
| `images` | string[] | Image URLs |
| `videos` | string[] | Video URLs |
| `first_shown` | string \| null | First shown, ISO 8601, UTC |
| `last_shown` | string \| null | Last shown (today for ads still running) |
| `active` | boolean \| null | Still running (Meta only) |
| `placements` | string[] | Placements (Meta only): facebook, instagram, messenger, threads or audience_network |
| `countries` | string[] | Countries shown in, two-letter codes (when the library publishes them) |
| `impressions` | {min, max} \| null | Impression range (when the library publishes it; reach range on TikTok) |
| `paid_by` | string \| null | Who paid (LinkedIn, and political ads on Meta) |

## AI answer <code>answer</code>

Returned by: [`ai_answers.chatgpt.get`](https://feedmcp.com/apis/ai_answers/chatgpt/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ai_answers.google_ai_overview.get`](https://feedmcp.com/apis/ai_answers/google_ai_overview/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ai_answers.google_ai_mode.get`](https://feedmcp.com/apis/ai_answers/google_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ai_answers.gemini.get`](https://feedmcp.com/apis/ai_answers/gemini/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ai_answers.perplexity.get`](https://feedmcp.com/apis/ai_answers/perplexity/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ai_answers.copilot.get`](https://feedmcp.com/apis/ai_answers/copilot/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ai_answers.bing_ai_mode.get`](https://feedmcp.com/apis/ai_answers/bing_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ai_answers.claude.get`](https://feedmcp.com/apis/ai_answers/claude/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ai_answers.grok.get`](https://feedmcp.com/apis/ai_answers/grok/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ai_answers.meta_ai.get`](https://feedmcp.com/apis/ai_answers/meta_ai/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ai_answers.doubao.get`](https://feedmcp.com/apis/ai_answers/doubao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ai_answers.deepseek.get`](https://feedmcp.com/apis/ai_answers/deepseek/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ai_answers.yuanbao.get`](https://feedmcp.com/apis/ai_answers/yuanbao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ai_answers.qwen.get`](https://feedmcp.com/apis/ai_answers/qwen/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `platform` | string | Always ai_answers |
| `type` | string | Always answer |
| `engine` | string | Which AI, as in the endpoint name, such as chatgpt or gemini |
| `status` | string | completed, or processing: still answering and not charged yet; call again later with only task_id |
| `task_id` | string | Collects this answer, valid for 24 hours. Collecting an answer you already paid for is free |
| `retry_after_seconds` | number | Suggested seconds to wait before calling again (only while processing) |
| `prompt` | string \| null | The question asked |
| `text` | string | The answer as plain text |
| `markdown` | string \| null | The answer with headings, lists and tables (null for Bing AI Mode, Grok, Meta AI, Doubao and Qwen) |
| `country` | string \| null | Country it was asked from (null for AIs without a country option) |
| `citations` | object[] | Sources of the answer: position, url, title and site. The two Google ones sometimes give the site, not the exact page; Doubao, Qwen and Grok list the pages they used, whether or not the text cites them |
| `links` | object[] | Links in the answer: url, text and site. For Doubao, Qwen and Yuanbao these are the videos shown with it |
| `search_queries` | string[] | Searches it ran (Doubao, Qwen and Grok for now; empty for the others) |
| `answered_at` | string \| null | When it was answered, ISO 8601, UTC |

## Product category <code>category</code>

Returned by: [`tiktok.shop.categories.list`](https://feedmcp.com/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Category ID; pass it as category_id to the category products endpoint |
| `platform` | string | Platform: tiktok |
| `name` | string | Category name, in English |
| `parent_id` | string \| null | ID of the parent category; null for top-level ones |
| `level` | number \| null | Level, 1 or 2 |
| `url` | string \| null | Category page link |
| `image` | string \| null | Category picture |

## Product <code>product</code>

Returned by: [`tiktok.shop.products.search`](https://feedmcp.com/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.shop.products.get`](https://feedmcp.com/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.shop.sellers.products.list`](https://feedmcp.com/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.shop.bestsellers.list`](https://feedmcp.com/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.shop.categories.products.list`](https://feedmcp.com/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`kuaishou.shop.bestsellers.list`](https://feedmcp.com/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.shop.products.search`](https://feedmcp.com/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.shop.products.get`](https://feedmcp.com/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.shop.products.get`](https://feedmcp.com/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.shop.products.search`](https://feedmcp.com/apis/douyin/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`jd.products.search`](https://feedmcp.com/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`jd.products.get`](https://feedmcp.com/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`jd.products.skus.list`](https://feedmcp.com/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`jd.shops.products.list`](https://feedmcp.com/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`taobao.products.search`](https://feedmcp.com/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`taobao.products.get`](https://feedmcp.com/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`alibaba1688.products.search`](https://feedmcp.com/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`alibaba1688.products.get`](https://feedmcp.com/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`alibaba1688.products.image.search`](https://feedmcp.com/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`amazon.products.search`](https://feedmcp.com/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`amazon.products.get`](https://feedmcp.com/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`amazon.products.price_history.get`](https://feedmcp.com/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`amazon.products.offers.list`](https://feedmcp.com/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`amazon.products.stock.get`](https://feedmcp.com/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`amazon.sellers.products.list`](https://feedmcp.com/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`amazon.bestsellers.list`](https://feedmcp.com/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`amazon.categories.products.list`](https://feedmcp.com/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`jd.products.images.get`](https://feedmcp.com/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`alibaba1688.shops.products.list`](https://feedmcp.com/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`alibaba1688.factories.products.list`](https://feedmcp.com/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`pinduoduo.products.search`](https://feedmcp.com/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`pinduoduo.products.subsidy.list`](https://feedmcp.com/apis/pinduoduo/products/subsidy/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`pinduoduo.shops.products.list`](https://feedmcp.com/apis/pinduoduo/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xianyu.products.search`](https://feedmcp.com/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xianyu.products.get`](https://feedmcp.com/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xianyu.sellers.products.list`](https://feedmcp.com/apis/xianyu/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`dewu.products.search`](https://feedmcp.com/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`dewu.products.sizes.get`](https://feedmcp.com/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`dewu.products.get`](https://feedmcp.com/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ebay.products.search`](https://feedmcp.com/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ebay.products.sold.search`](https://feedmcp.com/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`ebay.products.get`](https://feedmcp.com/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`etsy.products.search`](https://feedmcp.com/apis/etsy/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`etsy.products.get`](https://feedmcp.com/apis/etsy/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`etsy.shops.products.list`](https://feedmcp.com/apis/etsy/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`temu.products.search`](https://feedmcp.com/apis/temu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`temu.products.get`](https://feedmcp.com/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`shopee.products.search`](https://feedmcp.com/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`shopee.products.get`](https://feedmcp.com/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`facebook.marketplace.products.search`](https://feedmcp.com/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`facebook.marketplace.products.get`](https://feedmcp.com/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`aliexpress.products.search`](https://feedmcp.com/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`aliexpress.products.get`](https://feedmcp.com/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`walmart.products.search`](https://feedmcp.com/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`walmart.products.get`](https://feedmcp.com/apis/walmart/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`walmart.categories.products.list`](https://feedmcp.com/apis/walmart/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`alibaba.products.search`](https://feedmcp.com/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`alibaba.products.get`](https://feedmcp.com/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`google_shopping.products.search`](https://feedmcp.com/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`google_shopping.products.offers.list`](https://feedmcp.com/apis/google_shopping/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`google_shopping.products.price_history.get`](https://feedmcp.com/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`shopify.shops.products.list`](https://feedmcp.com/apis/shopify/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Product ID; pass it to the product and review endpoints |
| `platform` | string | Platform: tiktok, xiaohongshu, douyin, kuaishou, jd, taobao, alibaba1688, pinduoduo, xianyu, dewu, amazon, ebay, etsy, temu, shopee, aliexpress, walmart, alibaba, google_shopping, shopify or facebook |
| `url` | string \| null | Product page link |
| `title` | string \| null | Product title |
| `images` | string[] | Product images (the main image only in lists) |
| `price.amount` | number \| null | Price |
| `price.original` | number \| null | List price (only when discounted) |
| `price.max` | number | Top of the price range (Taobao, 1688, Xianyu, Dewu and AliExpress product endpoints, Alibaba.com and Shopify, when variants or quantities differ in price; amount is the lowest) |
| `price.after_discount` | number | Lower price than amount: after subsidies and coupons on Pinduoduo search, the flash-sale or subsidy price on JD.com variants, after the coupon on Taobao, or the running promotion on Alibaba.com |
| `price.basis` | string \| null | Which price amount is (Taobao search only): promotion is the affiliate price after coupon, page the product-page price, and list means only the list price was found, so amount is null |
| `price.currency` | string \| null | Currency, such as USD |
| `rating` | number \| null | Rating out of 5 |
| `review_count` | number \| null | Reviews |
| `sold_count` | number \| null | Units sold |
| `category` | string \| null | The most specific category |
| `shop.id` | string \| null | Shop ID; on TikTok Shop, 1688, Pinduoduo, Xianyu and Amazon, pass it to the shop's product list |
| `shop.name` | string \| null | Shop name |
| `shop.rating` | number \| null | Shop rating (product endpoints, Amazon and Google Shopping offers, and Etsy) |
| `shop.followers` | number \| null | Shop followers (product endpoint only) |
| `shop.sold_count` | number \| null | Shop units sold (product endpoint only) |
| `country` | string \| null | Country store, such as US |
| `description` | string \| null | Description (product endpoints and Shopify store products) |
| `variants[].options` | object | Variant options, such as {"Color": "Black"} (product endpoints and Shopify store products) |
| `variants[].price` | number \| null | Price of this variant; list price in original, currency as in price.currency |
| `variants[].stock` | number \| null | Units in stock for this variant |
| `variants[].in_stock` | boolean \| null | This variant in stock or not (Dewu price by size and Shopee) |
| `variants[].image` | string \| null | Picture of this variant |
| `variants[].sku` | string \| null | The store's own SKU (Shopify only) |
| `brand` | string \| null | Brand |
| `in_stock` | boolean \| null | In stock or not |
| `stock` | number \| null | Total units in stock; for this variant on JD.com variants, and what the default seller has left on Amazon |
| `stock_at_least` | number \| null | At least this many left when the exact count cannot be read (the seller limits purchases, or has 999 or more); stock is then null |
| `purchase_limit` | number \| null | Most units one buyer can order; null when there is no limit |
| `subsidized` | boolean \| null | In the 10-billion subsidy programme right now or not (Pinduoduo subsidy check only) |
| `good_rate` | number \| null | Positive-review rate, 0–1 (JD.com search and product endpoints, Douyin product search and Kuaishou best sellers) |
| `heat` | number \| null | Popularity figure shown by Kuaishou, such as 816000 (Kuaishou best sellers only) |
| `repurchase_rate` | number | Repurchase rate, 0–1 (1688 search only) |
| `min_order / unit` | number / string | Minimum order and its unit (1688 and Alibaba.com) |
| `price_tiers` | {min, max, price}[] | Price by quantity; a null max means and above (Alibaba.com and 1688 factory products) |
| `shop.url` | string | Link of the shop or seller |
| `shop.self_operated` | boolean | Sold by the platform itself (JD.com only) |
| `shop.years` | number | Years the supplier has been on the platform (1688 search and Alibaba.com) |
| `shop.review_count` | number | Reviews or feedback the shop or seller has |
| `shop.good_rate` | number | Positive feedback rate of the shop or seller, 0–1 (eBay, AliExpress product endpoint and Amazon offers) |
| `shop.country` | string | Country of the shop or supplier |
| `shop.on_time_rate` | number | Supplier's on-time delivery rate, 0–1 (Alibaba.com product endpoint only) |
| `shop.products` | number | Items the shop or seller lists |
| `condition` | string \| null | Condition, as the platform words it |
| `buy_box` | boolean \| null | Whether this seller holds the Buy Box (Amazon offers only); null when it was not marked this time |
| `multi_store` | boolean | True when the id works for offers, reviews and price history (Google Shopping search only) |
| `listing_type` | string | Buy It Now or Auction |
| `sold_at` | string \| null | Date it sold |
| `sold` | boolean \| null | Already sold or not |
| `location` | string \| null | Where the item is |
| `posted_at` | string \| null | When it was listed |
| `want_count` | number \| null | How many people want it (Xianyu only) |
| `view_count / collect_count` | number \| null | Views and favorites (Xianyu listing endpoint only) |
| `collect_count` | number \| null | Favorites (Dewu price by size only) |
| `spu_id` | string \| null | Product ID on Dewu in China; pass it to the [Dewu product endpoint](https://feedmcp.com/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs) for the price in CNY |
| `sponsored` | boolean | Sponsored placement or not (Amazon category products, AliExpress and Alibaba.com search) |
| `rank` | number | Position on the list, counted on across pages |
| `bestseller_ranks` | {rank, category}[] | Best seller rank by category (Amazon only) |
| `tags` | string[] | Promotion, service or product labels |
| `options` | {name, values}[] | Variant options (Douyin, Dewu, Etsy, Shopee and Alibaba.com, without a price for each) |
| `attributes` | {name, value}[] | Product specs, such as {"name": "Material", "value": "Stainless steel"}; the variant name on JD.com variants |
| `detail_images` | string[] | Pictures in the product description |
| `videos` | string[] | Product videos (Temu, Shopee, AliExpress and Alibaba.com product endpoints) |
| `shipping` | {fee, from, text} | Shipping fee, origin and note; a fee of 0 is free shipping |
| `price_history.lowest / highest` | {price, date} | Lowest and highest price on record, with the date (Amazon price history only) |
| `price_history.basis` | string | Which price the lowest and highest are taken from: buy_box, amazon (sold by Amazon), new (lowest third-party new) or new_fba (lowest third-party new, shipped by Amazon) |
| `price_history.points` | {date, buy_box, amazon, new, new_fba}[] | One row a day with the price at the end of that day; days without a change are left out. Null means no such offer at the time, and prices that never existed are left out |
| `price_history.tracked_since / updated_at` | string | When tracking started and when it was last updated |
| `store_prices[].store` | string | Store name (Google Shopping price history only) |
| `store_prices[].latest / lowest / highest` | {price, date} | Latest, lowest and highest price in this store, with the date; currency as in price.currency |
| `store_prices[].points` | {date, price}[] | Date and new price of every change, oldest first; days without a change are left out |

## Shop <code>shop</code>

Returned by: [`alibaba1688.shops.get`](https://feedmcp.com/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`alibaba1688.factories.search`](https://feedmcp.com/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`alibaba1688.factories.get`](https://feedmcp.com/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Seller member ID; pass it to the shop's product list and the factory profile |
| `platform` | string | Platform: alibaba1688 |
| `url` | string \| null | Shop link |
| `name` | string \| null | Shop name |
| `rating` | number \| null | Service rating out of 5 |
| `followers` | number \| null | Followers (shop endpoint only) |
| `years` | number \| null | Years on the platform |
| `badges` | string[] | Platform badges, in Chinese, such as 超级工厂 (super factory), 实力商家 (strength merchant), 源头旗舰 (source flagship) and 金牌制造 (gold manufacturer) |
| `impressions` | {name, count}[] | Buyers' impression tags and how often each came up |
| `attributes` | {name, value}[] | Basic facts, such as founding year and floor area |
| `description` | string \| null | About the factory |
| `location` | string \| null | City |
| `address` | string \| null | Full address |
| `established_at` | string \| null | Founding date |
| `main_products` | string[] | Main products |
| `employees` | string \| null | Staff, such as 101~200人 |
| `factory_area_m2` | number \| null | Floor area in square metres |
| `production_lines` | number \| null | Production lines |
| `equipment` | {name, model, brand, count}[] | Equipment |
| `processing_modes` | string[] | Processing modes, such as to drawing or to sample |
| `min_order` | string \| null | Minimum order |
| `annual_sales / monthly_output` | string \| null | Yearly sales and monthly output |
| `own_brands / patent_count` | string[] / number | Own brands and patents |
| `certifications` | string[] | Certificates |
| `audits` | string[] | Third-party audits, such as sgs or tuv |
| `vat_invoice` | boolean \| null | Issues VAT invoices or not |
| `repurchase_rate / response_rate / fulfillment_rate` | number \| null | Repurchase, response and fulfilment rates, 0–1 |
| `rankings` | {name, rank}[] | Rankings it is on, with position |
| `rank` | number \| null | Position in the search results; null for sponsored rows |
| `sponsored` | boolean \| null | Sponsored placement or not |
| `interested_buyers` | number \| null | Interested buyers |
| `tags` | string[] | Certificate and service labels, in Chinese |
| `products` | {id, title, url, image}[] | A few of its products; pass `id` to the product endpoint |
| `company` | object \| null | Business registration: name, credit_code, registered_capital, type, established_at, address and business_scope |
| `images / videos` | string[] | Factory photos and videos |

## Creator <code>creator</code>

Returned by: [`douyin.xingtu.creators.lookup`](https://feedmcp.com/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.xingtu.creators.search`](https://feedmcp.com/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.xingtu.creators.get`](https://feedmcp.com/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.xingtu.creators.similar.list`](https://feedmcp.com/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.pgy.creators.search`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.pgy.creators.get`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.pgy.creators.similar.list`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | The creator's ID on the marketing platform: the Xingtu ID on Douyin, the user ID on Xiaohongshu; every creator endpoint of that platform takes it |
| `platform` | string | Platform: douyin or xiaohongshu |
| `name` | string \| null | Name |
| `avatar` | string \| null | Avatar |
| `gender` | 'male' \| 'female' \| null | Gender |
| `location` | string \| null | Location |
| `account_id` | string \| null | The linked account ID (Douyin sec_user_id or Xiaohongshu user ID) for the account endpoints |
| `handle` | string \| null | Douyin handle or RED ID |
| `url` | string \| null | Creator page on Xingtu or PGY |
| `mcn` | string \| null | Agency (PGY profiles only) |
| `uid` | string \| null | Numeric Douyin uid (Xingtu only; the Ocean Engine creator endpoints take it) |
| `tags` | string[] | Content tags |
| `followers` | number \| null | Followers |
| `prices` | {type, price}[] | Rates in CNY: 21–60s and 60s+ videos on Xingtu (search results only; use the rates endpoint for all), picture and video notes on PGY |
| `metrics.expected_views` | number \| null | Expected views per video |
| `metrics.views_median_30d` | number \| null | Median views, last 30 days |
| `metrics.interaction_rate_30d` | number \| null | Interaction rate, last 30 days, 0–1 |
| `metrics.completion_rate_30d` | number \| null | Completion rate, last 30 days, 0–1 |
| `metrics.cpm_21_60s` | number \| null | Expected CPM for 21–60s videos (CNY) |
| `metrics.star_index` | number \| null | Xingtu star index |
| `metrics.read_median` | number \| null | PGY: median reads |
| `metrics.engagement_median` | number \| null | PGY: median engagements |
| `metrics.picture_read_cost` | number \| null | PGY: cost per read, picture notes (CNY) |

## Rate <code>rate</code>

Returned by: [`douyin.xingtu.creators.rates.get`](https://feedmcp.com/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `platform` | string | Platform |
| `type` | string | Kind of work, such as integrated or custom video |
| `price` | number \| null | Price |
| `original_price` | number \| null | List price |
| `currency` | string | Currency: CNY |
| `settlement` | string \| null | Settlement, such as fixed price |
| `available` | boolean \| null | Open for orders |

## Breakdown <code>breakdown</code>

Returned by: [`douyin.xingtu.creators.followers.get`](https://feedmcp.com/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.xingtu.creators.audience.get`](https://feedmcp.com/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.xingtu.creators.content_mix.get`](https://feedmcp.com/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.pgy.creators.followers.get`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.index.keywords.audience.get`](https://feedmcp.com/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.index.creators.audience.get`](https://feedmcp.com/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`similarweb.sites.audience.get`](https://feedmcp.com/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`google_trends.keywords.regions.list`](https://feedmcp.com/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `platform` | string | Platform |
| `dimension` | string | Dimension: gender, age, province, city, city_tier, device, interest, crowd (consumer groups) or content |
| `dimension` | string | Dimension: gender, age, search_traffic, interest, topic or site for website audiences; region for Google interest by region |
| `title` | string \| null | The platform's name for it, such as 年龄分布 |
| `summary` | string \| null | The one-line summary the platform gives |
| `items` | {label, value, share, tgi}[] | Count, share (0–1) and TGI (100 is average, above means stronger preference; Ocean Engine only) per item, largest first |

## Stats <code>stats</code>

Returned by: [`douyin.xingtu.creators.metrics`](https://feedmcp.com/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.xingtu.creators.costs.get`](https://feedmcp.com/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.pgy.creators.metrics`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.pgy.creators.performance`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.pgy.creators.costs.history`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.pgy.creators.followers.metrics`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.pgy.creators.followers.history`](https://feedmcp.com/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.pgy.keywords.metrics`](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`xiaohongshu.pgy.keywords.history`](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.index.keywords.history`](https://feedmcp.com/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.index.creators.metrics`](https://feedmcp.com/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`douyin.users.history`](https://feedmcp.com/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`wechat.index.history`](https://feedmcp.com/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `platform` | string | Platform |
| `subject_id` | string | Whose figures these are: creator ID or keyword |
| `period` | string \| null | Period covered; for day-by-day lists, the day (YYYY-MM-DD) |
| `metrics` | object | The figures, named on each endpoint page; rates are 0–1 and money is CNY |

## Transcript <code>transcript</code>

Returned by: [`youtube.videos.transcript.get`](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`tiktok.videos.transcript.get`](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`instagram.posts.transcript.get`](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`x.posts.transcript.get`](https://feedmcp.com/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`linkedin.posts.transcript.get`](https://feedmcp.com/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`reddit.posts.transcript.get`](https://feedmcp.com/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`meta.ads.transcript.get`](https://feedmcp.com/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)、[`facebook.posts.transcript.get`](https://feedmcp.com/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | The video or post ID, as the platform’s detail endpoint takes it |
| `platform` | string | Platform |
| `url` | string \| null | Video or post link |
| `language` | string \| null | Caption language (when the platform says) |
| `text` | string | The full transcript |
| `segments` | {start, end, text}[] | Timed segments in seconds (YouTube, TikTok, Instagram and Reddit; empty elsewhere) |
| `duration_seconds` | number \| null | Video length in seconds |
| `source` | 'captions' \| 'ai' \| null | captions (the platform’s own), ai (AI transcription) or null (not known) |

## Article stats <code>article_stats</code>

Returned by: [`wechat_mp.articles.stats`](https://feedmcp.com/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

| Field | Type | Description |
| --- | --- | --- |
| `platform` | string | Platform |
| `url` | string | Article link |
| `reads` | number \| null | Reads |
| `likes` | number \| null | Likes |
| `wows` | number \| null | "Wow" count |
| `shares` | number \| null | Shares |
| `favorites` | number \| null | Saves |
| `comments` | number \| null | Comments |

---

HTML version: https://feedmcp.com/docs/objects/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs

---

> Live page: [https://feedmcp.com/docs/objects/](https://feedmcp.com/docs/objects/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)
