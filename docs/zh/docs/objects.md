---
title: "统一对象 | FeedMCP 文档"
description: "内容、评论、账号、热榜、广告、商品、文章互动数据在所有平台上的统一字段。"
canonical: "https://feedmcp.com/zh/docs/objects/"
---
[文档](../docs.md)


# 统一对象

不管哪个平台，同一类数据都返回同样的字段。平台没有的字段是 `null`。

## 内容（帖子） <code>post</code>

用到它的接口：[`xiaohongshu.notes.get`](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.users.notes.list`](https://feedmcp.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.notes.search`](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.videos.get`](https://feedmcp.com/zh/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.users.videos.list`](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.videos.search`](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_mp.articles.get`](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_mp.accounts.articles.list`](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`weibo.posts.get`](https://feedmcp.com/zh/apis/weibo/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`weibo.users.posts.list`](https://feedmcp.com/zh/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`weibo.posts.search`](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`bilibili.videos.get`](https://feedmcp.com/zh/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`bilibili.users.videos.list`](https://feedmcp.com/zh/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`bilibili.videos.search`](https://feedmcp.com/zh/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.videos.search`](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.videos.get`](https://feedmcp.com/zh/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.users.videos.list`](https://feedmcp.com/zh/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`youtube.videos.search`](https://feedmcp.com/zh/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`youtube.videos.get`](https://feedmcp.com/zh/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`youtube.channels.videos.list`](https://feedmcp.com/zh/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`instagram.users.posts.list`](https://feedmcp.com/zh/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`instagram.posts.get`](https://feedmcp.com/zh/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`instagram.hashtags.posts.list`](https://feedmcp.com/zh/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`instagram.reels.search`](https://feedmcp.com/zh/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.posts.search`](https://feedmcp.com/zh/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.posts.get`](https://feedmcp.com/zh/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.users.posts.list`](https://feedmcp.com/zh/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`threads.posts.search`](https://feedmcp.com/zh/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`threads.posts.get`](https://feedmcp.com/zh/apis/threads/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`threads.users.posts.list`](https://feedmcp.com/zh/apis/threads/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`telegram.channels.posts.list`](https://feedmcp.com/zh/apis/telegram/channels/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`telegram.posts.get`](https://feedmcp.com/zh/apis/telegram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`reddit.posts.search`](https://feedmcp.com/zh/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`reddit.subreddits.posts.list`](https://feedmcp.com/zh/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`reddit.posts.get`](https://feedmcp.com/zh/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`linkedin.posts.search`](https://feedmcp.com/zh/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`linkedin.posts.get`](https://feedmcp.com/zh/apis/linkedin/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`linkedin.companies.posts.list`](https://feedmcp.com/zh/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`facebook.pages.posts.list`](https://feedmcp.com/zh/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`facebook.posts.get`](https://feedmcp.com/zh/apis/facebook/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`pinterest.pins.search`](https://feedmcp.com/zh/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`pinterest.pins.get`](https://feedmcp.com/zh/apis/pinterest/pins/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`pinterest.boards.pins.list`](https://feedmcp.com/zh/apis/pinterest/boards/pins/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`kuaishou.videos.search`](https://feedmcp.com/zh/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`kuaishou.videos.get`](https://feedmcp.com/zh/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`kuaishou.users.videos.list`](https://feedmcp.com/zh/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_channels.users.videos.list`](https://feedmcp.com/zh/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_channels.videos.get`](https://feedmcp.com/zh/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`zhihu.posts.search`](https://feedmcp.com/zh/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`zhihu.questions.get`](https://feedmcp.com/zh/apis/zhihu/questions/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`zhihu.questions.answers.list`](https://feedmcp.com/zh/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`zhihu.answers.get`](https://feedmcp.com/zh/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`zhihu.users.answers.list`](https://feedmcp.com/zh/apis/zhihu/users/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.xingtu.creators.videos.list`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.xingtu.videos.report.get`](https://feedmcp.com/zh/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.creators.notes.list`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.notes.get`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.notes.trending`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.index.videos.search`](https://feedmcp.com/zh/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.index.creators.videos.list`](https://feedmcp.com/zh/apis/douyin/index/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_mp.articles.search`](https://feedmcp.com/zh/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_channels.videos.search`](https://feedmcp.com/zh/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_channels.users.live_replays.list`](https://feedmcp.com/zh/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.communities.posts.list`](https://feedmcp.com/zh/apis/x/communities/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.lists.posts.list`](https://feedmcp.com/zh/apis/x/lists/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.posts.quotes.list`](https://feedmcp.com/zh/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.users.mentions.list`](https://feedmcp.com/zh/apis/x/users/mentions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.posts.thread.list`](https://feedmcp.com/zh/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.posts.article.get`](https://feedmcp.com/zh/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 平台上的 ID，可以直接传给这个平台的详情接口：TikTok、抖音作品 ID，YouTube 视频 ID，Instagram、Threads 短码，X 帖子 ID，Telegram「频道/编号」，Reddit 短 ID，LinkedIn 帖子的 activity 数字，Pinterest Pin 数字 ID，快手 3x 开头的作品 ID，视频号作品 ID，知乎回答、问题或文章 ID，小红书笔记 ID，BV 号，微博 ID，公众号文章 ID |
| `platform` | string | 平台：tiktok、youtube、instagram、x、threads、telegram、reddit、linkedin、facebook、pinterest、xiaohongshu、douyin、kuaishou、wechat_mp、wechat_channels、weibo、zhihu、bilibili |
| `type` | string | video 视频、note 图文笔记、article 文章、post 帖子（微博、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Instagram 图片帖）、question 知乎问题、answer 知乎回答 |
| `url` | string | 原文链接 |
| `title` | string \| null | 标题（YouTube、Reddit、Pinterest、B 站、小红书、公众号有；知乎回答是所属问题的标题；其他平台为 null） |
| `text` | string \| null | 正文或文案 |
| `created_at` | string \| null | 发布时间，ISO 8601，UTC |
| `author.id` | string \| null | 作者 ID，可以直接传给这个平台的账号接口 |
| `author.name` | string \| null | 作者昵称 |
| `metrics.views` | number \| null | 播放或阅读数（平台不公开时为 null） |
| `metrics.likes` | number \| null | 点赞数（Reddit 是得分，Facebook 是表情回应总数） |
| `metrics.comments` | number \| null | 评论数 |
| `metrics.shares` | number \| null | 分享或转发数（X 是转帖数） |
| `metrics.quotes` | number \| null | 引用数（X、Threads） |
| `metrics.reactions` | number \| null | 表情回应总数（只有 Telegram） |
| `metrics.answers` | number \| null | 回答数（只有知乎问题） |
| `metrics.upvote_ratio` | number \| null | 点赞比例，0 到 1（只有 Reddit） |
| `metrics.repins` | number \| null | 转存数（只有 Pinterest） |
| `metrics.favorites` | number \| null | 收藏数（X 是书签数，Pinterest 是保存数） |
| `cover` | string \| null | 封面图地址 |
| `duration_seconds` | number \| null | 视频时长（秒） |
| `tags` | string[] | 话题标签（Reddit 是帖子的分类标签） |
| `community` | string \| null | 所在版块（只有 Reddit） |
| `link` | string \| null | Pin 指向的网页（只有 Pinterest） |

## 评论 <code>comment</code>

用到它的接口：[`xiaohongshu.notes.comments.list`](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.videos.comments.list`](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_mp.articles.comments.list`](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`weibo.posts.comments.list`](https://feedmcp.com/zh/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`bilibili.videos.comments.list`](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.videos.comments.list`](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.shop.products.reviews.list`](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`youtube.videos.comments.list`](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`instagram.posts.comments.list`](https://feedmcp.com/zh/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.posts.replies.list`](https://feedmcp.com/zh/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`threads.posts.replies.list`](https://feedmcp.com/zh/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`reddit.posts.comments.list`](https://feedmcp.com/zh/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`facebook.posts.comments.list`](https://feedmcp.com/zh/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`kuaishou.videos.comments.list`](https://feedmcp.com/zh/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_channels.videos.comments.list`](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`zhihu.answers.comments.list`](https://feedmcp.com/zh/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.videos.comments.replies.list`](https://feedmcp.com/zh/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.videos.comments.replies.list`](https://feedmcp.com/zh/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.notes.comments.replies.list`](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`kuaishou.videos.comments.replies.list`](https://feedmcp.com/zh/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`zhihu.comments.replies.list`](https://feedmcp.com/zh/apis/zhihu/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`weibo.comments.replies.list`](https://feedmcp.com/zh/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`instagram.posts.comments.replies.list`](https://feedmcp.com/zh/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`bilibili.videos.comments.replies.list`](https://feedmcp.com/zh/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_mp.articles.comments.replies.list`](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`youtube.videos.comments.replies.list`](https://feedmcp.com/zh/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_channels.videos.comments.replies.list`](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.shop.products.reviews.list`](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`jd.products.reviews.list`](https://feedmcp.com/zh/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba1688.products.reviews.list`](https://feedmcp.com/zh/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`amazon.products.reviews.list`](https://feedmcp.com/zh/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`shopee.products.reviews.list`](https://feedmcp.com/zh/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`aliexpress.products.reviews.list`](https://feedmcp.com/zh/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`walmart.products.reviews.list`](https://feedmcp.com/zh/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`google_shopping.products.reviews.list`](https://feedmcp.com/zh/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 评论 ID |
| `platform` | string | 平台 |
| `text` | string \| null | 评论内容 |
| `created_at` | string \| null | 发布时间，ISO 8601，UTC |
| `author.id` | string \| null | 评论者 ID（公众号留言没有） |
| `author.name` | string \| null | 评论者昵称 |
| `likes` | number \| null | 点赞数（Reddit 是得分，Facebook 是表情回应数） |
| `reply_count` | number \| null | 回复数 |
| `replies_token` | string \| null | 取这条评论的回复要传的令牌（只有 YouTube，传给[评论的回复](https://feedmcp.com/zh/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)） |
| `rating` | number \| null | 星级，1–5（只有商品评价） |
| `variant` | string \| null | 买的规格（只有商品评价） |
| `images` | string[] | 买家晒图（只有商品评价） |
| `verified_purchase` | boolean \| null | 是否已验证购买（TikTok Shop、亚马逊、沃尔玛和 Shopee 的商品评价） |
| `title` | string | 评价标题（亚马逊、沃尔玛和 Google 购物） |
| `original_text` | string | 评价人写的原文；只有速卖通，text 是英文译文时才有 |
| `videos` | string[] | 买家视频（京东和 Shopee 评价，有视频时才有） |
| `location` | string | 评价者所在省份或国家（京东、1688、亚马逊、速卖通） |
| `follow_up` | {text, created_at} | 追评（京东和速卖通，写了追评才有） |
| `tags` | string[] | 买家选的印象标签，例如「保温效果好」（只有小红书商品评价） |
| `quantity` | number \| null | 买了几件（只有 1688） |
| `seller_reply` | string \| null | 商家回复（1688 和 Shopee，平台给了才有） |
| `source` | string \| null | 评价来自哪个网站（只有 Google 购物） |

## 账号 <code>account</code>

用到它的接口：[`xiaohongshu.users.get`](https://feedmcp.com/zh/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.users.get`](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_mp.accounts.get`](https://feedmcp.com/zh/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`weibo.users.get`](https://feedmcp.com/zh/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`bilibili.users.get`](https://feedmcp.com/zh/apis/bilibili/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.users.get`](https://feedmcp.com/zh/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.shop.creators.get`](https://feedmcp.com/zh/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`youtube.channels.get`](https://feedmcp.com/zh/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`instagram.users.get`](https://feedmcp.com/zh/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.users.get`](https://feedmcp.com/zh/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`threads.users.get`](https://feedmcp.com/zh/apis/threads/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`telegram.channels.get`](https://feedmcp.com/zh/apis/telegram/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`reddit.subreddits.get`](https://feedmcp.com/zh/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`linkedin.users.get`](https://feedmcp.com/zh/apis/linkedin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`linkedin.companies.get`](https://feedmcp.com/zh/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`facebook.pages.get`](https://feedmcp.com/zh/apis/facebook/pages/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`meta.advertisers.search`](https://feedmcp.com/zh/apis/meta/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`google.advertisers.search`](https://feedmcp.com/zh/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`kuaishou.users.get`](https://feedmcp.com/zh/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_channels.users.get`](https://feedmcp.com/zh/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`zhihu.users.get`](https://feedmcp.com/zh/apis/zhihu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.users.search`](https://feedmcp.com/zh/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.users.search`](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.users.search`](https://feedmcp.com/zh/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`kuaishou.users.search`](https://feedmcp.com/zh/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`zhihu.users.search`](https://feedmcp.com/zh/apis/zhihu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`weibo.users.search`](https://feedmcp.com/zh/apis/weibo/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`instagram.users.search`](https://feedmcp.com/zh/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`youtube.channels.search`](https://feedmcp.com/zh/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`bilibili.users.search`](https://feedmcp.com/zh/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat.accounts.search`](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_mp.accounts.owner.get`](https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.users.followers.list`](https://feedmcp.com/zh/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.users.following.list`](https://feedmcp.com/zh/apis/x/users/following/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.posts.retweeters.list`](https://feedmcp.com/zh/apis/x/posts/retweeters/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.communities.get`](https://feedmcp.com/zh/apis/x/communities/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.communities.members.list`](https://feedmcp.com/zh/apis/x/communities/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.lists.members.list`](https://feedmcp.com/zh/apis/x/lists/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.lists.followers.list`](https://feedmcp.com/zh/apis/x/lists/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.users.search`](https://feedmcp.com/zh/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 账号 ID，就是这个平台账号接口要的 id：TikTok、Instagram、X、Threads 是用户名，Telegram 是频道名，Reddit 是版块名，LinkedIn 是主页链接 /in/ 或 /company/ 后面那一串，Facebook 是主页名或数字 ID，YouTube 是 UC 开头的频道 ID，抖音是 sec_user_id，快手是数字用户 ID，视频号是 v2_…@finder，知乎是主页链接里的用户 ID，小红书是用户 ID，B 站和微博是 UID，公众号是原始 ID |
| `platform` | string | 平台 |
| `name` | string \| null | 昵称 |
| `handle` | string \| null | 平台号：用户名、抖音号、小红书号、微信号 |
| `uid` | string \| null | 抖音数字 uid（只有抖音账号；巨量算数的达人接口要用） |
| `bio` | string \| null | 简介 |
| `avatar` | string \| null | 头像地址 |
| `url` | string \| null | 主页链接 |
| `verified` | boolean \| null | 是否认证 |
| `verified_reason` | string \| null | 认证说明或认证主体 |
| `metrics.followers` | number \| null | 粉丝数 |
| `metrics.following` | number \| null | 关注数 |
| `metrics.posts` | number \| null | 作品或文章数 |
| `metrics.likes` | number \| null | 获赞数 |
| `metrics.views` | number \| null | 总播放量（只有 YouTube 频道） |
| `metrics.employees` | number \| null | 员工数（只有 LinkedIn 公司） |
| `metrics.weekly_active_users` | number \| null | 每周活跃人数（只有 Reddit 版块） |
| `metrics.articles` | number \| null | 文章数（只有知乎账号搜索） |
| `metrics.products` | number \| null | 橱窗里的商品数（只有 TikTok Shop 带货达人） |
| `metrics.sold` | number \| null | 累计卖出的件数（只有 TikTok Shop 带货达人） |
| `metrics.avg_views` | number \| null | 平均播放（只有 TikTok Shop 带货达人） |
| `categories` | string[] | 带货类目，英文（只有 TikTok Shop 带货达人） |
| `private` | boolean \| null | 是否私密账号（只有 Instagram 账号搜索） |
| `owner` | object \| null | 公众号注册主体：name 公司名、country、registered_at 注册时间、verified_at 认证日期、third_party_services 授权的第三方（只有公众号主体接口） |
| `metrics.ads` | number \| null | 大约有多少条广告（只有 Google 广告主） |
| `metrics.instagram_followers` | number \| null | 关联的 Instagram 粉丝数（只有 Meta 广告主） |
| `location` | string \| null | 地区（LinkedIn、Facebook） |
| `category` | string \| null | 类别：Facebook 主页类别、LinkedIn 公司行业、微信账号类型（公众号、服务号、视频号、小程序） |
| `website` | string \| null | 官网（LinkedIn 公司、Facebook 主页） |
| `experience` | object[] | LinkedIn 个人公开的任职组织：organization、location、start、end |
| `education` | object[] | LinkedIn 个人公开的学校和组织：school、start、end |

## 热榜条目 <code>trend</code>

用到它的接口：[`douyin.trends.list`](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`weibo.trends.list`](https://feedmcp.com/zh/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`bilibili.trends.list`](https://feedmcp.com/zh/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.trends.list`](https://feedmcp.com/zh/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.trends.list`](https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`kuaishou.trends.list`](https://feedmcp.com/zh/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`zhihu.trends.list`](https://feedmcp.com/zh/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.keywords.related`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.index.keywords.related`](https://feedmcp.com/zh/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.index.trends.list`](https://feedmcp.com/zh/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat.keywords.related`](https://feedmcp.com/zh/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xianyu.trends.list`](https://feedmcp.com/zh/apis/xianyu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`google_search.keywords.related.list`](https://feedmcp.com/zh/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`google_trends.suggestions.list`](https://feedmcp.com/zh/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`google_trends.trending.list`](https://feedmcp.com/zh/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`google_trends.keywords.related.list`](https://feedmcp.com/zh/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `rank` | number | 排名；0 表示置顶 |
| `platform` | string | 平台 |
| `keyword` | string | 热搜词 |
| `heat` | number \| null | 热度值（各平台口径不同） |
| `label` | string \| null | 标签，例如「置顶」「热」 |
| `url` | string \| null | 在平台上搜索这个词的链接 |
| `growth_pct` | number \| null | 比上一段同样长的时间多搜了百分之几（只有 label 是 rising 的有） |
| `breakout` | boolean | true 表示涨得特别快（Google 标的「飙升」） |
| `started_at` | string \| null | 什么时候开始热起来，ISO 8601，UTC |
| `news` | object[] | 相关新闻：title 标题、url 链接、source 哪家媒体 |

## 网站 <code>site</code>

用到它的接口：[`similarweb.sites.get`](https://feedmcp.com/zh/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`similarweb.sites.similar.list`](https://feedmcp.com/zh/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ahrefs.domains.get`](https://feedmcp.com/zh/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`semrush.domains.get`](https://feedmcp.com/zh/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`seo.domains.competitors.list`](https://feedmcp.com/zh/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`seo.domains.referring_domains.list`](https://feedmcp.com/zh/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `rank` | number | 名次：同类网站里 1 是最像的，竞争对手和来源网站按返回顺序 |
| `id` | string | 域名，可以直接传给其他查网站的接口 |
| `platform` | string | 数据来自哪里：similarweb、ahrefs、semrush、seo |
| `url` | string | 网站链接 |
| `name` | string \| null | 公司或网站名（同类网站里是 null） |
| `description` | string \| null | 网站介绍 |
| `category` | string \| null | 类目，英文，例如 lifestyle/fashion_and_apparel |
| `similarity` | number \| null | 相似度，0–1，越大越像 |
| `month` | string \| null | 哪个月的数据，YYYY-MM |
| `country` | string \| null | 流量和排名词是哪个国家的 |
| `metrics.monthly_visits` | number \| null | 一个月的访问次数（估算） |
| `metrics.bounce_rate` | number \| null | 跳出率，0–1：只看一页就走的占多少 |
| `metrics.pages_per_visit` | number \| null | 每次访问看几页 |
| `metrics.avg_visit_seconds` | number \| null | 平均每次停留多少秒 |
| `metrics.global_rank` | number \| null | 全球排名 |
| `metrics.country_rank` | number \| null | 在它访问量最大的那个国家的排名 |
| `metrics.category_rank` | number \| null | 在同类目里的排名 |
| `metrics.domain_rating` | number \| null | Ahrefs 域名评分 DR，0–100 |
| `metrics.authority_score` | number \| null | Semrush 权威分，0–100 |
| `metrics.monthly_traffic` | number \| null | 每月自然搜索流量（估算） |
| `metrics.keywords` | number \| null | 在 Google 上有排名的关键词数 |
| `metrics.shared_keywords` | number \| null | 两个网站都有排名的关键词数 |
| `metrics.average_position` | number \| null | 这个网站在共同关键词上的平均排名 |
| `metrics.traffic_value_usd` | number \| null | 这些自然流量用广告来买每月大约多少美元 |
| `metrics.paid_traffic / paid_keywords / paid_traffic_cost_usd` | number \| null | 每月搜索广告流量、投了多少个词、大约花多少美元 |
| `metrics.backlinks` | number \| null | 外链数 |
| `metrics.dofollow_backlinks / nofollow_backlinks` | number \| null | dofollow 和 nofollow 的外链各多少 |
| `metrics.referring_domains` | number \| null | 有多少个网站链接过来 |
| `metrics.ai_visibility` | number \| null | 在 AI 回答里的可见度，0–100 |
| `metrics.referring_pages / nofollow_pages` | number \| null | 这个网站有多少个网页链接过来，其中多少是 nofollow |
| `metrics.link_rank` | number \| null | 这些链接有多强，0–1000 |
| `metrics.spam_score` | number \| null | 垃圾分，0–100，越高越可疑 |
| `first_seen_at` | string \| null | 第一次发现它链接过来的时间，ISO 8601 |
| `top_country` | string \| null | 自然流量最多的国家 |
| `top_rankings` | object[] | 带来最多流量的词，最多 10 个：keyword、position 排第几、url、volume、monthly_traffic、difficulty、cpc_usd、intents |
| `top_countries` | {country, share}[] | 访问最多的几个国家和占比（0–1） |
| `traffic_sources` | {source, share}[] | 流量来源前三名，从多到少：direct 直接访问、organic 自然搜索、paid 付费搜索、referrals 外链、social_organic 社交、mail 邮件、gen_ai AI 等。占比多半只公开第一名的，其他为 null |
| `social_sources` | {name, share}[] | 社交流量里各平台的占比（0–1） |
| `top_keywords` | string[] | 带来流量最多的搜索词 |
| `similar_sites` | string[] | 同类网站的域名，最多 10 个 |
| `company` | object \| null | 公司信息：name、founded 成立年份、employees_min / employees_max 员工数区间、country、city |

## 关键词 <code>keyword</code>

用到它的接口：[`google_search.keywords.volume.list`](https://feedmcp.com/zh/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ahrefs.keywords.get`](https://feedmcp.com/zh/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ahrefs.keywords.related.list`](https://feedmcp.com/zh/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`semrush.keywords.get`](https://feedmcp.com/zh/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`seo.domains.keywords.list`](https://feedmcp.com/zh/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`seo.domains.keyword_gap.list`](https://feedmcp.com/zh/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`seo.keywords.metrics.list`](https://feedmcp.com/zh/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`seo.keywords.suggestions.list`](https://feedmcp.com/zh/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`seo.keywords.ai_volume.list`](https://feedmcp.com/zh/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `keyword` | string | 关键词 |
| `platform` | string | 数据来自哪里：ahrefs、semrush、google_search、seo |
| `country` | string \| null | 哪个国家的数据，两位国家代码 |
| `type` | string | idea 相关词、question 问句 |
| `volume` | number \| null | 一个月大约搜多少次；没有数字时为 null |
| `volume_range` | string \| null | 月搜索量的区间，例如 1000+、10000+、<100 |
| `difficulty` | number \| null | 难度，0–100，越大越难排到前 10 |
| `difficulty_level` | string \| null | 难度档：easy、medium、hard、super_hard；没有数据时为 null |
| `cpc_usd` | number \| null | 搜索广告每次点击大约多少美元 |
| `competition` | number \| null | 广告主抢这个词的激烈程度，0–1 |
| `competition_level` | string \| null | 广告主抢这个词的激烈程度：low、medium、high |
| `bid_low_usd / bid_high_usd` | number \| null | 广告排到结果上方，出价大约从多少到多少美元 |
| `intents` | string[] | 搜索意图：informational 找资料、navigational 找某个网站、commercial 比较选购、transactional 要下单 |
| `position` | number \| null | 你查的网站在自然结果里排第几；没有排名时为 null |
| `absolute_position` | number \| null | 连广告、图片等一起数排第几 |
| `url` | string \| null | 排名的网页 |
| `monthly_traffic` | number \| null | 这个词每月大约带来多少访问 |
| `competitor_position / competitor_url / competitor_traffic` | number \| string \| null | 竞品排第几、哪个网页在排名、这个词每月大约给它带来多少访问 |
| `referring_domains_needed` | number \| null | 排到前 10 大约要多少个网站链接过来 |
| `referring_domains_median` | number \| null | 现在排在前面的网页，有多少个网站链接过来（中位数） |
| `monthly` | {month, volume}[] | 最近 12 个月每月的搜索量，从早到晚，month 是 YYYY-MM |
| `related_keywords / questions` | {keyword, volume, difficulty}[] | 相关词和问句，各最多 30 个，搜得最多的在前 |
| `updated_at` | string \| null | 数字是什么时候更新的，ISO 8601 |

## 外链 <code>backlink</code>

用到它的接口：[`ahrefs.domains.backlinks.list`](https://feedmcp.com/zh/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`seo.domains.backlinks.list`](https://feedmcp.com/zh/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `source_url / source_title` | string / string \| null | 链接所在的网页和它的标题 |
| `source_domain` | string \| null | 来源网站的域名 |
| `target_url` | string \| null | 指向哪个网页 |
| `anchor` | string \| null | 链接文字；图片链接多半为 null |
| `platform` | string | 数据来自哪里：ahrefs 或 seo |
| `domain_rating` | number \| null | 来源网站的 DR，0–100 |
| `domain_rank / page_rank` | number \| null | 来源网站、来源网页有多强，0–1000 |
| `links_from_domain` | number \| null | 这个网站一共有多少条链接指过来，这里只列一条 |
| `dofollow` | boolean \| null | 是不是 dofollow（会传递权重） |
| `link_type` | string \| null | anchor 文字链接、image 图片、redirect 跳转、canonical 标准网址、other 其他 |
| `spam_score` | number \| null | 来源网页的垃圾分，0–100，越高越可疑 |
| `language / country` | string \| null | 来源网页的语言和国家 |
| `first_seen_at / last_seen_at` | string \| null | 第一次和最近一次发现这条链接的时间，ISO 8601 |

## 锚文本 <code>anchor</code>

用到它的接口：[`seo.domains.anchors.list`](https://feedmcp.com/zh/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `anchor` | string \| null | 链接文字；没有文字（多半是图片）时为 null |
| `type` | string \| null | text 有文字、no_text 没有文字 |
| `platform` | string | 固定是 seo |
| `metrics.backlinks` | number \| null | 用这种文字的链接数 |
| `metrics.referring_domains / nofollow_domains` | number \| null | 有多少个网站在用，其中多少是 nofollow |
| `metrics.link_rank` | number \| null | 这些链接有多强，0–1000 |
| `metrics.spam_score` | number \| null | 垃圾分，0–100，越高越可疑 |
| `first_seen_at` | string \| null | 第一次发现的时间，ISO 8601 |

## 网站里的网页 <code>site_page</code>

用到它的接口：[`seo.domains.pages.list`](https://feedmcp.com/zh/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id / url` | string | 网页的网址 |
| `platform` | string | 固定是 seo |
| `metrics.monthly_traffic` | number \| null | 每月大约从 Google 自然搜索来多少访问 |
| `metrics.traffic_value_usd` | number \| null | 这些流量用广告来买每月大约多少美元 |
| `metrics.keywords` | number \| null | 有排名的关键词数 |
| `metrics.keywords_top_3 / keywords_top_10` | number \| null | 排在前 3、前 10 的关键词数 |
| `metrics.keywords_new / keywords_up / keywords_down` | number \| null | 新有排名、排名上升、排名下降的关键词数 |

## 搜索结果 <code>search_result</code>

用到它的接口：[`google_search.results.search`](https://feedmcp.com/zh/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `position` | number | 自然结果里排第几，翻页后接着数 |
| `url` | string | 网页链接 |
| `title` | string \| null | 标题 |
| `snippet` | string \| null | 摘要 |
| `site` | string \| null | 网站名 |
| `date` | string \| null | Google 显示的日期原文，例如 Dec 8, 2026、4 weeks ago |
| `platform` | string | 固定是 google_search |

## 热度走势 <code>interest</code>

用到它的接口：[`google_trends.keywords.history.get`](https://feedmcp.com/zh/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`google_trends.keywords.compare.list`](https://feedmcp.com/zh/apis/google_trends/keywords/compare/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `keyword` | string | 关键词 |
| `platform` | string | 固定是 google_trends |
| `country` | string | 哪个国家或地区 |
| `time` | string | 最近多久，和传的 time 一样 |
| `points` | {date, value}[] | 走势，从早到晚。value 0–100，这段时间里最高的是 100；对比几个词时，所有词里最高的是 100 |

## 网页体检 <code>page_audit</code>

用到它的接口：[`web.pages.audit.get`](https://feedmcp.com/zh/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 最后打开的网址 |
| `platform` | string | 固定是 web |
| `url / final_url` | string | 你传的网址和跳转后的网址 |
| `redirects` | {url, status}[] | 中间跳转过哪些网址 |
| `response_ms` | number | 多久开始返回网页，毫秒（从我们的服务器访问） |
| `html_bytes` | number | 网页源码多大，字节 |
| `indexable` | boolean \| null | 搜索引擎能不能收录；读不到 robots.txt 时为 null |
| `issues` | object[] | 发现的问题，重的在前：code 编号、level（error 严重、warning 要改、notice 提醒）、message 英文说明、message_zh 中文说明、count 有几处 |
| `title / description` | string \| null | 标题和网页描述 |
| `canonical` | string \| null | 标准网址 |
| `lang` | string \| null | 网页写明的语言 |
| `h1` | string[] | 主标题 |
| `headings` | object | 各级标题各有几个：h1 到 h6 |
| `word_count` | number | 正文字数：中文、日文按字算，其他按词算 |
| `images` | {total, missing_alt} | 图片数，以及多少张没写替代文字 |
| `links` | {internal, external, nofollow} | 站内链接、站外链接和带 nofollow 的链接数 |
| `structured_data` | string[] | 结构化数据（JSON-LD）的类型，例如 Product、FAQPage |
| `open_graph / twitter_card` | object / string \| null | 分享到社交平台时的卡片信息 |
| `hreflang` | {lang, url}[] | 其他语言版本的网址 |
| `robots_directives` | string[] | 网页给搜索引擎的指令原文，例如 index, follow |
| `robots_txt` | object \| null | found 有没有这个文件、sitemaps 写了哪些站点地图、crawlers 各家爬虫能不能读这一页（allowed）；读不到时为 null |

## 网页测速 <code>page_speed</code>

用到它的接口：[`web.pages.speed.get`](https://feedmcp.com/zh/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `status` | string | completed 已测完；processing 还在测，这次没扣费，过一会儿只传 task_id 再调一次 |
| `task_id` | string | 取这次结果用的编号，24 小时内有效。已经收过费的结果再取不收费 |
| `retry_after_seconds` | number | 只有 processing 时有：建议隔多少秒再来取 |
| `id` | string | 最后打开的网址 |
| `platform` | string | 固定是 web |
| `url / final_url` | string | 你传的网址和跳转后的网址 |
| `device` | string | mobile 手机、desktop 电脑 |
| `tested_at` | string \| null | 什么时候测的，ISO 8601，UTC |
| `scores` | object | 四项得分，0–100：performance 性能、accessibility 无障碍、best_practices 最佳做法、seo |
| `lab` | object | 测出来的用时，毫秒：fcp_ms 出现第一块内容、lcp_ms 出现最大一块内容、tbt_ms 卡住多久、speed_index_ms 整体出现速度、interactive_ms 能流畅操作、server_response_ms 服务器响应；cls 是画面跳动的程度，越小越好 |
| `page_bytes` | number \| null | 整个网页一共下载多少字节 |
| `issues` | object[] | 没通过的检查项，速度的在前：id、category（performance、accessibility、best_practices、seo）、title、detail、score（0–100） |

## 广告 <code>ad</code>

用到它的接口：[`tiktok.ads.search`](https://feedmcp.com/zh/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.ads.get`](https://feedmcp.com/zh/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`linkedin.ads.search`](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`linkedin.ads.get`](https://feedmcp.com/zh/apis/linkedin/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`meta.ads.search`](https://feedmcp.com/zh/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`meta.advertisers.ads.list`](https://feedmcp.com/zh/apis/meta/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`meta.ads.get`](https://feedmcp.com/zh/apis/meta/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`google.advertisers.ads.list`](https://feedmcp.com/zh/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`google.ads.get`](https://feedmcp.com/zh/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 广告 ID，可以直接传给这个广告库的详情接口：Meta 是广告库 ID，Google 是「AR…/CR…」，LinkedIn 和 TikTok 是数字 ID |
| `platform` | string | 广告库：meta、google、linkedin、tiktok |
| `url` | string \| null | 广告在广告库里的链接 |
| `advertiser.id` | string \| null | 广告主 ID：Meta 是 Facebook 主页 ID，Google 是 AR 开头的 ID，可以直接传给广告主的广告列表 |
| `advertiser.name` | string \| null | 广告主名字 |
| `format` | string \| null | 广告格式，例如 image、video、text、dpa（动态商品广告）、Carousel Ad |
| `headline` | string \| null | 标题 |
| `text` | string \| null | 正文文案 |
| `cta` | string \| null | 按钮文字，例如 Shop now |
| `landing_url` | string \| null | 落地页 |
| `images` | string[] | 图片地址 |
| `videos` | string[] | 视频地址 |
| `first_shown` | string \| null | 开始投放的时间，ISO 8601，UTC |
| `last_shown` | string \| null | 最近一次投放的时间（还在投放的广告是今天） |
| `active` | boolean \| null | 是否还在投放（只有 Meta） |
| `placements` | string[] | 投放位置（只有 Meta）：facebook、instagram、messenger、threads、audience_network |
| `countries` | string[] | 投放的国家，两位代码（平台公开时才有） |
| `impressions` | {min, max} \| null | 展示量区间（平台公开时才有；TikTok 是触达人数区间） |
| `paid_by` | string \| null | 出资方（LinkedIn，以及 Meta 的政治广告） |

## AI 回答 <code>answer</code>

用到它的接口：[`ai_answers.chatgpt.get`](https://feedmcp.com/zh/apis/ai_answers/chatgpt/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.google_ai_overview.get`](https://feedmcp.com/zh/apis/ai_answers/google_ai_overview/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.google_ai_mode.get`](https://feedmcp.com/zh/apis/ai_answers/google_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.gemini.get`](https://feedmcp.com/zh/apis/ai_answers/gemini/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.perplexity.get`](https://feedmcp.com/zh/apis/ai_answers/perplexity/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.copilot.get`](https://feedmcp.com/zh/apis/ai_answers/copilot/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.bing_ai_mode.get`](https://feedmcp.com/zh/apis/ai_answers/bing_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.claude.get`](https://feedmcp.com/zh/apis/ai_answers/claude/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.grok.get`](https://feedmcp.com/zh/apis/ai_answers/grok/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.meta_ai.get`](https://feedmcp.com/zh/apis/ai_answers/meta_ai/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.doubao.get`](https://feedmcp.com/zh/apis/ai_answers/doubao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.deepseek.get`](https://feedmcp.com/zh/apis/ai_answers/deepseek/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.yuanbao.get`](https://feedmcp.com/zh/apis/ai_answers/yuanbao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.qwen.get`](https://feedmcp.com/zh/apis/ai_answers/qwen/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `platform` | string | 固定是 ai_answers |
| `type` | string | 固定是 answer |
| `engine` | string | 哪家 AI，和接口名里的一样，例如 chatgpt、gemini |
| `status` | string | completed 已答完；processing 还在答，这次没扣费，过一会儿只传 task_id 再调一次 |
| `task_id` | string | 取这个回答用的编号，24 小时内有效。已经收过费的回答再取不收费 |
| `retry_after_seconds` | number | 建议隔多少秒再来取（只有 processing 时有） |
| `prompt` | string \| null | 问的问题 |
| `text` | string | 回答正文，纯文字 |
| `markdown` | string \| null | 回答正文，保留标题、列表和表格（Bing AI 模式、Grok、Meta AI、豆包和千问没有，是 null） |
| `country` | string \| null | 从哪个国家提问的（不能选国家的 AI，这里是 null） |
| `citations` | object[] | 回答的来源：position 第几条、url、title、site 网站。Google 的两个有时只给到网站，不到具体页面；豆包、千问和 Grok 给的是它参考的网页，不分有没有在正文里引用 |
| `links` | object[] | 回答里带的链接：url、text、site。豆包、千问和元宝的是回答里展示的视频 |
| `search_queries` | string[] | 它搜过的词（现在豆包、千问和 Grok 有，别家是空的） |
| `answered_at` | string \| null | 回答的时间，ISO 8601，UTC |

## 商品类目 <code>category</code>

用到它的接口：[`tiktok.shop.categories.list`](https://feedmcp.com/zh/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 类目编号，可以直接传给类目商品接口的 category_id |
| `platform` | string | 平台：tiktok |
| `name` | string | 类目名，英文 |
| `parent_id` | string \| null | 上级类目的编号；一级类目是 null |
| `level` | number \| null | 第几级，1 或 2 |
| `url` | string \| null | 类目页链接 |
| `image` | string \| null | 类目图片 |

## 商品 <code>product</code>

用到它的接口：[`tiktok.shop.products.search`](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.shop.products.get`](https://feedmcp.com/zh/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.shop.sellers.products.list`](https://feedmcp.com/zh/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.shop.bestsellers.list`](https://feedmcp.com/zh/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.shop.categories.products.list`](https://feedmcp.com/zh/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`kuaishou.shop.bestsellers.list`](https://feedmcp.com/zh/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.shop.products.search`](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.shop.products.get`](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.shop.products.get`](https://feedmcp.com/zh/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.shop.products.search`](https://feedmcp.com/zh/apis/douyin/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`jd.products.search`](https://feedmcp.com/zh/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`jd.products.get`](https://feedmcp.com/zh/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`jd.products.skus.list`](https://feedmcp.com/zh/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`jd.shops.products.list`](https://feedmcp.com/zh/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`taobao.products.search`](https://feedmcp.com/zh/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`taobao.products.get`](https://feedmcp.com/zh/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba1688.products.search`](https://feedmcp.com/zh/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba1688.products.get`](https://feedmcp.com/zh/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba1688.products.image.search`](https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`amazon.products.search`](https://feedmcp.com/zh/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`amazon.products.get`](https://feedmcp.com/zh/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`amazon.products.price_history.get`](https://feedmcp.com/zh/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`amazon.products.offers.list`](https://feedmcp.com/zh/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`amazon.products.stock.get`](https://feedmcp.com/zh/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`amazon.sellers.products.list`](https://feedmcp.com/zh/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`amazon.bestsellers.list`](https://feedmcp.com/zh/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`amazon.categories.products.list`](https://feedmcp.com/zh/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`jd.products.images.get`](https://feedmcp.com/zh/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba1688.shops.products.list`](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba1688.factories.products.list`](https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`pinduoduo.products.search`](https://feedmcp.com/zh/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`pinduoduo.products.subsidy.list`](https://feedmcp.com/zh/apis/pinduoduo/products/subsidy/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`pinduoduo.shops.products.list`](https://feedmcp.com/zh/apis/pinduoduo/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xianyu.products.search`](https://feedmcp.com/zh/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xianyu.products.get`](https://feedmcp.com/zh/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xianyu.sellers.products.list`](https://feedmcp.com/zh/apis/xianyu/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`dewu.products.search`](https://feedmcp.com/zh/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`dewu.products.sizes.get`](https://feedmcp.com/zh/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`dewu.products.get`](https://feedmcp.com/zh/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ebay.products.search`](https://feedmcp.com/zh/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ebay.products.sold.search`](https://feedmcp.com/zh/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ebay.products.get`](https://feedmcp.com/zh/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`etsy.products.search`](https://feedmcp.com/zh/apis/etsy/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`etsy.products.get`](https://feedmcp.com/zh/apis/etsy/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`etsy.shops.products.list`](https://feedmcp.com/zh/apis/etsy/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`temu.products.search`](https://feedmcp.com/zh/apis/temu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`temu.products.get`](https://feedmcp.com/zh/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`shopee.products.search`](https://feedmcp.com/zh/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`shopee.products.get`](https://feedmcp.com/zh/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`facebook.marketplace.products.search`](https://feedmcp.com/zh/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`facebook.marketplace.products.get`](https://feedmcp.com/zh/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`aliexpress.products.search`](https://feedmcp.com/zh/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`aliexpress.products.get`](https://feedmcp.com/zh/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`walmart.products.search`](https://feedmcp.com/zh/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`walmart.products.get`](https://feedmcp.com/zh/apis/walmart/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`walmart.categories.products.list`](https://feedmcp.com/zh/apis/walmart/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba.products.search`](https://feedmcp.com/zh/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba.products.get`](https://feedmcp.com/zh/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`google_shopping.products.search`](https://feedmcp.com/zh/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`google_shopping.products.offers.list`](https://feedmcp.com/zh/apis/google_shopping/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`google_shopping.products.price_history.get`](https://feedmcp.com/zh/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`shopify.shops.products.list`](https://feedmcp.com/zh/apis/shopify/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 商品 ID，可以直接传给商品详情和商品评价接口 |
| `platform` | string | 平台：tiktok、xiaohongshu、douyin、kuaishou、jd、taobao、alibaba1688、pinduoduo、xianyu、dewu、amazon、ebay、etsy、temu、shopee、aliexpress、walmart、alibaba、google_shopping、shopify、facebook |
| `url` | string \| null | 商品页链接 |
| `title` | string \| null | 商品标题 |
| `images` | string[] | 商品图片（列表里只有主图） |
| `price.amount` | number \| null | 售价 |
| `price.original` | number \| null | 原价（有折扣时才有） |
| `price.max` | number | 价格区间的上限（淘宝、1688、闲鱼、得物、速卖通详情、阿里国际站和 Shopify，规格或数量不同价格不同时才有；amount 是最低价） |
| `price.after_discount` | number | 比 amount 更低的到手价：拼多多搜索是算上补贴和优惠券后的价，京东各规格是秒杀价或百亿补贴价，淘宝是券后价，阿里国际站是正在进行的促销价 |
| `price.basis` | string \| null | amount 是哪种价（只有淘宝搜索）：promotion 推广渠道的券后价，page 商品页价，list 只拿到划线价，这时 amount 是 null |
| `price.currency` | string \| null | 币种，例如 USD |
| `rating` | number \| null | 评分，满分 5 |
| `review_count` | number \| null | 评价数 |
| `sold_count` | number \| null | 销量 |
| `category` | string \| null | 最细一级的类目 |
| `shop.id` | string \| null | 店铺 ID；TikTok Shop、1688、拼多多、闲鱼和亚马逊的可以直接传给店铺的商品接口 |
| `shop.name` | string \| null | 店铺名 |
| `shop.rating` | number \| null | 店铺评分（商品详情、亚马逊和 Google 购物的报价、Etsy） |
| `shop.followers` | number \| null | 店铺粉丝数（只有商品详情） |
| `shop.sold_count` | number \| null | 店铺总销量（只有商品详情） |
| `country` | string \| null | 国家站，例如 US |
| `description` | string \| null | 商品描述（商品详情和 Shopify 店铺商品） |
| `variants[].options` | object | 规格，例如 {"Color": "Black"}（商品详情和 Shopify 店铺商品） |
| `variants[].price` | number \| null | 这个规格的售价；原价在 original，币种同 price.currency |
| `variants[].stock` | number \| null | 这个规格的库存 |
| `variants[].in_stock` | boolean \| null | 这个规格有没有货（得物各尺码价格和 Shopee） |
| `variants[].image` | string \| null | 这个规格的图片 |
| `variants[].sku` | string \| null | 商家自己的货号（只有 Shopify） |
| `brand` | string \| null | 品牌 |
| `in_stock` | boolean \| null | 是否有货 |
| `stock` | number \| null | 总库存；京东各规格是这个规格的库存，亚马逊是默认卖家剩下的件数 |
| `stock_at_least` | number \| null | 数不清确切件数时，至少还有多少件（卖家限购，或不少于 999 件）；这时 stock 是 null |
| `purchase_limit` | number \| null | 每人最多买几件；没有限购时是 null |
| `subsidized` | boolean \| null | 现在在不在百亿补贴里（只有拼多多百亿补贴查询） |
| `good_rate` | number \| null | 好评率，0–1（京东搜索和详情、抖音商品搜索、快手带货榜） |
| `heat` | number \| null | 快手显示的人气值，例如 816000（只有快手带货榜） |
| `repurchase_rate` | number | 复购率，0–1（只有 1688 搜索） |
| `min_order / unit` | number / string | 起订量和计量单位（1688 和阿里国际站） |
| `price_tiers` | {min, max, price}[] | 按数量的阶梯价，max 为 null 是「以上」（阿里国际站和 1688 工厂商品） |
| `shop.url` | string | 店铺或卖家主页链接 |
| `shop.self_operated` | boolean | 是否平台自营（只有京东） |
| `shop.years` | number | 供应商开店年数（1688 搜索和阿里国际站） |
| `shop.review_count` | number | 店铺或卖家收到的评价数 |
| `shop.good_rate` | number | 店铺或卖家好评率，0–1（eBay、速卖通详情和亚马逊报价） |
| `shop.country` | string | 店铺或供应商所在国家 |
| `shop.on_time_rate` | number | 供应商准时交货率，0–1（只有阿里国际站详情） |
| `shop.products` | number | 店铺或卖家在售的件数 |
| `condition` | string \| null | 成色，平台上的原文 |
| `buy_box` | boolean \| null | 是不是默认下单的卖家（只有亚马逊报价）；null 是这次没标出来 |
| `multi_store` | boolean | true 表示 id 可以接着查各店报价、评价和历史价格（只有 Google 购物搜索） |
| `listing_type` | string | 一口价还是拍卖，例如 Buy It Now、Auction |
| `sold_at` | string \| null | 成交日期 |
| `sold` | boolean \| null | 是否已经卖出 |
| `location` | string \| null | 商品所在地 |
| `posted_at` | string \| null | 发布或上架时间 |
| `want_count` | number \| null | 想要的人数（只有闲鱼） |
| `view_count / collect_count` | number \| null | 浏览数和收藏数（只有闲鱼商品详情） |
| `collect_count` | number \| null | 收藏数（只有得物各尺码价格） |
| `spu_id` | string \| null | 国内得物的商品编号，拿它查[得物商品价格](https://feedmcp.com/zh/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)就是人民币价 |
| `sponsored` | boolean | 是不是广告位（亚马逊类目商品、速卖通和阿里国际站搜索） |
| `rank` | number | 在列表里的名次，翻页后接着往下数 |
| `bestseller_ranks` | {rank, category}[] | 各类目的畅销排名（只有亚马逊） |
| `tags` | string[] | 促销、服务或商品标签 |
| `options` | {name, values}[] | 可选规格（抖音、得物、Etsy、Shopee 和阿里国际站，不分规格给价格） |
| `attributes` | {name, value}[] | 商品参数，例如 {"name": "材质", "value": "不锈钢"}；京东各规格里是这个规格的名字 |
| `detail_images` | string[] | 详情页里的长图 |
| `videos` | string[] | 商品视频链接（Temu、Shopee、速卖通和阿里国际站的商品详情） |
| `shipping` | {fee, from, text} | 运费、发货地和说明；fee 为 0 是包邮 |
| `price_history.lowest / highest` | {price, date} | 有记录以来的最低价和最高价，以及哪天出现的（只有亚马逊历史价格） |
| `price_history.basis` | string | 最低价、最高价按哪种价格算：buy_box 购物车价、amazon 亚马逊自营、new 第三方新品最低价、new_fba 亚马逊配送的第三方新品最低价 |
| `price_history.points` | {date, buy_box, amazon, new, new_fba}[] | 一天一行，是当天结束时的价格，价格没变的日子不列；null 是那时没有这种报价，从来没有过的价格不列 |
| `price_history.tracked_since / updated_at` | string | 从什么时候开始有记录，最近一次更新时间 |
| `store_prices[].store` | string | 商家名（只有 Google 购物历史价格） |
| `store_prices[].latest / lowest / highest` | {price, date} | 这家店的最新价、最低价和最高价，以及哪天出现的；币种同 price.currency |
| `store_prices[].points` | {date, price}[] | 每次变价的日期和新价格，按时间从早到晚；价格没变的日子不列 |

## 店铺 <code>shop</code>

用到它的接口：[`alibaba1688.shops.get`](https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba1688.factories.search`](https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba1688.factories.get`](https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 卖家会员编号，可以直接传给店铺商品和工厂档案接口 |
| `platform` | string | 平台：alibaba1688 |
| `url` | string \| null | 店铺链接 |
| `name` | string \| null | 店铺名 |
| `rating` | number \| null | 服务评分，满分 5 |
| `followers` | number \| null | 粉丝数（只有店铺资料） |
| `years` | number \| null | 开店年数 |
| `badges` | string[] | 平台给的标识，例如超级工厂、实力商家、源头旗舰、金牌制造 |
| `impressions` | {name, count}[] | 买家印象标签和提到的次数 |
| `attributes` | {name, value}[] | 店铺基本信息，例如成立时间、企业面积 |
| `description` | string \| null | 工厂介绍 |
| `location` | string \| null | 所在城市 |
| `address` | string \| null | 详细地址 |
| `established_at` | string \| null | 成立日期 |
| `main_products` | string[] | 主营产品 |
| `employees` | string \| null | 员工人数，例如 101~200人 |
| `factory_area_m2` | number \| null | 厂房面积（平方米） |
| `production_lines` | number \| null | 产线数 |
| `equipment` | {name, model, brand, count}[] | 设备 |
| `processing_modes` | string[] | 加工方式，例如来图加工、来样加工 |
| `min_order` | string \| null | 起订量 |
| `annual_sales / monthly_output` | string \| null | 年交易额和月产量 |
| `own_brands / patent_count` | string[] / number | 自有品牌和专利数 |
| `certifications` | string[] | 资质证书 |
| `audits` | string[] | 第三方验厂，例如 sgs、tuv |
| `vat_invoice` | boolean \| null | 能不能开增值税专用发票 |
| `repurchase_rate / response_rate / fulfillment_rate` | number \| null | 回头率、响应率、履约率，0–1 |
| `rankings` | {name, rank}[] | 上了哪些榜、第几名 |
| `rank` | number \| null | 在搜索结果里的名次；广告位是 null |
| `sponsored` | boolean \| null | 是不是广告位 |
| `interested_buyers` | number \| null | 意向客户数 |
| `tags` | string[] | 认证和服务标签，例如 ISO 9001认证、可开专票 |
| `products` | {id, title, url, image}[] | 几个代表商品，`id` 可以传给商品详情 |
| `company` | object \| null | 工商登记：name、credit_code、registered_capital、type、established_at、address、business_scope |
| `images / videos` | string[] | 工厂照片和视频 |

## 达人 <code>creator</code>

用到它的接口：[`douyin.xingtu.creators.lookup`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.xingtu.creators.search`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.xingtu.creators.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.xingtu.creators.similar.list`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.creators.search`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.creators.get`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.creators.similar.list`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 营销平台上的达人 ID：抖音是星图 ID，小红书是用户 ID；同一平台的达人类接口都用它 |
| `platform` | string | 内容平台：douyin、xiaohongshu |
| `name` | string \| null | 昵称 |
| `avatar` | string \| null | 头像 |
| `gender` | 'male' \| 'female' \| null | 性别 |
| `location` | string \| null | 地区 |
| `account_id` | string \| null | 对应的内容平台账号 ID（抖音 sec_user_id、小红书用户 ID），可以传给账号接口 |
| `handle` | string \| null | 抖音号、小红书号 |
| `url` | string \| null | 星图或蒲公英上的达人主页 |
| `mcn` | string \| null | 签约机构（只有蒲公英博主资料） |
| `uid` | string \| null | 抖音数字 uid（只有星图；巨量算数的达人接口要用） |
| `tags` | string[] | 内容标签 |
| `followers` | number \| null | 粉丝数 |
| `prices` | {type, price}[] | 报价（人民币）：星图是 21–60 秒和 60 秒以上视频（只有搜索结果带，完整报价用报价接口），蒲公英是图文和视频笔记 |
| `metrics.expected_views` | number \| null | 星图预估的单条播放量 |
| `metrics.views_median_30d` | number \| null | 近 30 天播放中位数 |
| `metrics.interaction_rate_30d` | number \| null | 近 30 天互动率，0–1 |
| `metrics.completion_rate_30d` | number \| null | 近 30 天完播率，0–1 |
| `metrics.cpm_21_60s` | number \| null | 21–60 秒视频的预估 CPM（元） |
| `metrics.star_index` | number \| null | 星图指数 |
| `metrics.read_median` | number \| null | 蒲公英：阅读中位数 |
| `metrics.engagement_median` | number \| null | 蒲公英：互动中位数 |
| `metrics.picture_read_cost` | number \| null | 蒲公英：图文单次阅读成本（元） |

## 报价 <code>rate</code>

用到它的接口：[`douyin.xingtu.creators.rates.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `platform` | string | 平台 |
| `type` | string | 合作类型，例如植入视频、定制视频 |
| `price` | number \| null | 报价 |
| `original_price` | number \| null | 原价 |
| `currency` | string | 币种：CNY |
| `settlement` | string \| null | 结算方式，例如固定价格 |
| `available` | boolean \| null | 是否开放接单 |

## 分布 <code>breakdown</code>

用到它的接口：[`douyin.xingtu.creators.followers.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.xingtu.creators.audience.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.xingtu.creators.content_mix.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.creators.followers.get`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.index.keywords.audience.get`](https://feedmcp.com/zh/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.index.creators.audience.get`](https://feedmcp.com/zh/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`similarweb.sites.audience.get`](https://feedmcp.com/zh/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`google_trends.keywords.regions.list`](https://feedmcp.com/zh/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `platform` | string | 平台 |
| `dimension` | string | 维度：gender、age、province、city、city_tier、device、interest、crowd（八大人群）、content |
| `dimension` | string | 维度：网站受众是 gender、age、search_traffic、interest、topic、site，Google 分地区热度是 region |
| `title` | string \| null | 平台上的名称，例如年龄分布 |
| `summary` | string \| null | 平台给的一句话结论，例如「31到40岁居多,占比42%」 |
| `items` | {label, value, share, tgi}[] | 每一项的人数（或条数）、占比（0–1）和 TGI（偏好度，100 是平均，大于 100 表示更偏好；只有巨量算数给），从多到少 |

## 数据指标 <code>stats</code>

用到它的接口：[`douyin.xingtu.creators.metrics`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.xingtu.creators.costs.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.creators.metrics`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.creators.performance`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.creators.costs.history`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.creators.followers.metrics`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.creators.followers.history`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.keywords.metrics`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.keywords.history`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.index.keywords.history`](https://feedmcp.com/zh/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.index.creators.metrics`](https://feedmcp.com/zh/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.users.history`](https://feedmcp.com/zh/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat.index.history`](https://feedmcp.com/zh/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `platform` | string | 平台 |
| `subject_id` | string | 这组数据属于谁：达人 ID 或关键词 |
| `period` | string \| null | 统计周期；按天列出的数据是那一天（YYYY-MM-DD） |
| `metrics` | object | 指标，名字见每个接口页；比例都是 0–1，金额都是人民币元 |

## 字幕 <code>transcript</code>

用到它的接口：[`youtube.videos.transcript.get`](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.videos.transcript.get`](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`instagram.posts.transcript.get`](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.posts.transcript.get`](https://feedmcp.com/zh/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`linkedin.posts.transcript.get`](https://feedmcp.com/zh/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`reddit.posts.transcript.get`](https://feedmcp.com/zh/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`meta.ads.transcript.get`](https://feedmcp.com/zh/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`facebook.posts.transcript.get`](https://feedmcp.com/zh/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 视频或帖子的 ID，和这个平台详情接口用的一样 |
| `platform` | string | 平台 |
| `url` | string \| null | 视频或帖子链接 |
| `language` | string \| null | 字幕语言（平台给的时候才有） |
| `text` | string | 字幕全文 |
| `segments` | {start, end, text}[] | 带时间的分段，单位秒（YouTube、TikTok、Instagram、Reddit 有，其他平台为空） |
| `duration_seconds` | number \| null | 视频时长（秒） |
| `source` | 'captions' \| 'ai' \| null | captions 平台自带字幕、ai AI 转写、null 不确定 |

## 文章互动数据 <code>article_stats</code>

用到它的接口：[`wechat_mp.articles.stats`](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `platform` | string | 平台 |
| `url` | string | 文章链接 |
| `reads` | number \| null | 阅读数 |
| `likes` | number \| null | 点赞数 |
| `wows` | number \| null | 「在看」数 |
| `shares` | number \| null | 分享数 |
| `favorites` | number \| null | 收藏数 |
| `comments` | number \| null | 留言数 |

---

网页版: https://feedmcp.com/zh/docs/objects/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs

---

> 在线文档：[https://feedmcp.com/zh/docs/objects/](https://feedmcp.com/zh/docs/objects/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)
