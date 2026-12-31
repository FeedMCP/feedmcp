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

用到它的接口：[`xiaohongshu.notes.comments.list`](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.videos.comments.list`](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_mp.articles.comments.list`](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`weibo.posts.comments.list`](https://feedmcp.com/zh/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`bilibili.videos.comments.list`](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.videos.comments.list`](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.shop.products.reviews.list`](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`youtube.videos.comments.list`](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`instagram.posts.comments.list`](https://feedmcp.com/zh/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.posts.replies.list`](https://feedmcp.com/zh/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`threads.posts.replies.list`](https://feedmcp.com/zh/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`reddit.posts.comments.list`](https://feedmcp.com/zh/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`facebook.posts.comments.list`](https://feedmcp.com/zh/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`kuaishou.videos.comments.list`](https://feedmcp.com/zh/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_channels.videos.comments.list`](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`zhihu.answers.comments.list`](https://feedmcp.com/zh/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.videos.comments.replies.list`](https://feedmcp.com/zh/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.videos.comments.replies.list`](https://feedmcp.com/zh/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.notes.comments.replies.list`](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`kuaishou.videos.comments.replies.list`](https://feedmcp.com/zh/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`zhihu.comments.replies.list`](https://feedmcp.com/zh/apis/zhihu/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`weibo.comments.replies.list`](https://feedmcp.com/zh/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`instagram.posts.comments.replies.list`](https://feedmcp.com/zh/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`bilibili.videos.comments.replies.list`](https://feedmcp.com/zh/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_mp.articles.comments.replies.list`](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`youtube.videos.comments.replies.list`](https://feedmcp.com/zh/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_channels.videos.comments.replies.list`](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`jd.products.reviews.list`](https://feedmcp.com/zh/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`amazon.products.reviews.list`](https://feedmcp.com/zh/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`aliexpress.products.reviews.list`](https://feedmcp.com/zh/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`walmart.products.reviews.list`](https://feedmcp.com/zh/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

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
| `verified_purchase` | boolean \| null | 是否已验证购买（TikTok Shop、亚马逊和沃尔玛的商品评价） |
| `title` | string | 评价标题（亚马逊和沃尔玛） |
| `original_text` | string | 评价人写的原文；只有速卖通，text 是英文译文时才有 |
| `videos` | string[] | 买家视频（只有京东评价，有视频时才有） |
| `location` | string | 评价者所在省份或国家（京东、亚马逊、速卖通） |
| `follow_up` | {text, created_at} | 追评（京东和速卖通，写了追评才有） |

## 账号 <code>account</code>

用到它的接口：[`xiaohongshu.users.get`](https://feedmcp.com/zh/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.users.get`](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_mp.accounts.get`](https://feedmcp.com/zh/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`weibo.users.get`](https://feedmcp.com/zh/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`bilibili.users.get`](https://feedmcp.com/zh/apis/bilibili/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.users.get`](https://feedmcp.com/zh/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`youtube.channels.get`](https://feedmcp.com/zh/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`instagram.users.get`](https://feedmcp.com/zh/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.users.get`](https://feedmcp.com/zh/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`threads.users.get`](https://feedmcp.com/zh/apis/threads/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`telegram.channels.get`](https://feedmcp.com/zh/apis/telegram/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`reddit.subreddits.get`](https://feedmcp.com/zh/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`linkedin.users.get`](https://feedmcp.com/zh/apis/linkedin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`linkedin.companies.get`](https://feedmcp.com/zh/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`facebook.pages.get`](https://feedmcp.com/zh/apis/facebook/pages/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`meta.advertisers.search`](https://feedmcp.com/zh/apis/meta/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`google.advertisers.search`](https://feedmcp.com/zh/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`kuaishou.users.get`](https://feedmcp.com/zh/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_channels.users.get`](https://feedmcp.com/zh/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`zhihu.users.get`](https://feedmcp.com/zh/apis/zhihu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.users.search`](https://feedmcp.com/zh/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.users.search`](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.users.search`](https://feedmcp.com/zh/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`kuaishou.users.search`](https://feedmcp.com/zh/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`zhihu.users.search`](https://feedmcp.com/zh/apis/zhihu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`weibo.users.search`](https://feedmcp.com/zh/apis/weibo/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`instagram.users.search`](https://feedmcp.com/zh/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`youtube.channels.search`](https://feedmcp.com/zh/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`bilibili.users.search`](https://feedmcp.com/zh/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat.accounts.search`](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat_mp.accounts.owner.get`](https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.users.followers.list`](https://feedmcp.com/zh/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.users.following.list`](https://feedmcp.com/zh/apis/x/users/following/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.posts.retweeters.list`](https://feedmcp.com/zh/apis/x/posts/retweeters/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.communities.get`](https://feedmcp.com/zh/apis/x/communities/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.communities.members.list`](https://feedmcp.com/zh/apis/x/communities/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.lists.members.list`](https://feedmcp.com/zh/apis/x/lists/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.lists.followers.list`](https://feedmcp.com/zh/apis/x/lists/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.users.search`](https://feedmcp.com/zh/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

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

用到它的接口：[`douyin.trends.list`](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`weibo.trends.list`](https://feedmcp.com/zh/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`bilibili.trends.list`](https://feedmcp.com/zh/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.trends.list`](https://feedmcp.com/zh/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`x.trends.list`](https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`kuaishou.trends.list`](https://feedmcp.com/zh/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`zhihu.trends.list`](https://feedmcp.com/zh/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.keywords.related`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.index.keywords.related`](https://feedmcp.com/zh/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.index.trends.list`](https://feedmcp.com/zh/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`wechat.keywords.related`](https://feedmcp.com/zh/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `rank` | number | 排名；0 表示置顶 |
| `platform` | string | 平台 |
| `keyword` | string | 热搜词 |
| `heat` | number \| null | 热度值（各平台口径不同） |
| `label` | string \| null | 标签，例如「置顶」「热」 |
| `url` | string \| null | 在平台上搜索这个词的链接 |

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

用到它的接口：[`ai_answers.chatgpt.get`](https://feedmcp.com/zh/apis/ai_answers/chatgpt/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.google_ai_overview.get`](https://feedmcp.com/zh/apis/ai_answers/google_ai_overview/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.google_ai_mode.get`](https://feedmcp.com/zh/apis/ai_answers/google_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.gemini.get`](https://feedmcp.com/zh/apis/ai_answers/gemini/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.perplexity.get`](https://feedmcp.com/zh/apis/ai_answers/perplexity/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ai_answers.copilot.get`](https://feedmcp.com/zh/apis/ai_answers/copilot/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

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
| `markdown` | string \| null | 回答正文，保留标题、列表和表格 |
| `country` | string \| null | 从哪个国家提问的（Perplexity 和 Copilot 不能选国家，这里是 null） |
| `citations` | object[] | 回答标出的来源：position 第几条、url、title、site 网站。Google 的两个只给到网站，不到具体页面 |
| `links` | object[] | 回答正文里带的链接：url、text、site |
| `answered_at` | string \| null | 回答的时间，ISO 8601，UTC |

## 商品 <code>product</code>

用到它的接口：[`tiktok.shop.products.search`](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.shop.products.get`](https://feedmcp.com/zh/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`tiktok.shop.sellers.products.list`](https://feedmcp.com/zh/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.shop.products.search`](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.shop.products.get`](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.shop.products.get`](https://feedmcp.com/zh/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`jd.products.search`](https://feedmcp.com/zh/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba1688.products.search`](https://feedmcp.com/zh/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba1688.products.get`](https://feedmcp.com/zh/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba1688.products.image.search`](https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`amazon.products.search`](https://feedmcp.com/zh/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`amazon.products.get`](https://feedmcp.com/zh/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`amazon.bestsellers.list`](https://feedmcp.com/zh/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`amazon.categories.products.list`](https://feedmcp.com/zh/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`jd.products.images.get`](https://feedmcp.com/zh/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba1688.shops.products.list`](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`pinduoduo.products.search`](https://feedmcp.com/zh/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`pinduoduo.shops.products.list`](https://feedmcp.com/zh/apis/pinduoduo/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xianyu.products.search`](https://feedmcp.com/zh/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xianyu.products.get`](https://feedmcp.com/zh/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ebay.products.search`](https://feedmcp.com/zh/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ebay.products.sold.search`](https://feedmcp.com/zh/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`ebay.products.get`](https://feedmcp.com/zh/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`etsy.products.search`](https://feedmcp.com/zh/apis/etsy/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`etsy.products.get`](https://feedmcp.com/zh/apis/etsy/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`temu.products.search`](https://feedmcp.com/zh/apis/temu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`temu.products.get`](https://feedmcp.com/zh/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`facebook.marketplace.products.search`](https://feedmcp.com/zh/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`facebook.marketplace.products.get`](https://feedmcp.com/zh/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`aliexpress.products.search`](https://feedmcp.com/zh/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`aliexpress.products.get`](https://feedmcp.com/zh/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`walmart.products.search`](https://feedmcp.com/zh/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba.products.search`](https://feedmcp.com/zh/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba.products.get`](https://feedmcp.com/zh/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 商品 ID，可以直接传给商品详情和商品评价接口 |
| `platform` | string | 平台：tiktok、xiaohongshu、douyin、jd、alibaba1688、pinduoduo、xianyu、amazon、ebay、etsy、temu、aliexpress、walmart、alibaba、facebook |
| `url` | string \| null | 商品页链接 |
| `title` | string \| null | 商品标题 |
| `images` | string[] | 商品图片（列表里只有主图） |
| `price.amount` | number \| null | 售价 |
| `price.original` | number \| null | 原价（有折扣时才有） |
| `price.max` | number | 价格区间的上限（1688、闲鱼、速卖通详情和阿里国际站，规格或数量不同价格不同时才有；amount 是最低价） |
| `price.after_discount` | number | 比 amount 更低的到手价：拼多多搜索是算上补贴和优惠券后的价，阿里国际站是正在进行的促销价 |
| `price.currency` | string \| null | 币种，例如 USD |
| `rating` | number \| null | 评分，满分 5 |
| `review_count` | number \| null | 评价数 |
| `sold_count` | number \| null | 销量 |
| `category` | string \| null | 最细一级的类目 |
| `shop.id` | string \| null | 店铺 ID；TikTok Shop、1688 和拼多多的可以直接传给店铺的商品接口 |
| `shop.name` | string \| null | 店铺名 |
| `shop.rating` | number \| null | 店铺评分（只有商品详情） |
| `shop.followers` | number \| null | 店铺粉丝数（只有商品详情） |
| `shop.sold_count` | number \| null | 店铺总销量（只有商品详情） |
| `country` | string \| null | 国家站，例如 US |
| `description` | string \| null | 商品描述（只有商品详情） |
| `variants[].options` | object | 规格，例如 {"Color": "Black"}（只有商品详情） |
| `variants[].price` | number \| null | 这个规格的售价；原价在 original，币种同 price.currency |
| `variants[].stock` | number \| null | 这个规格的库存 |
| `variants[].image` | string \| null | 这个规格的图片 |
| `brand` | string | 品牌（亚马逊、eBay、Temu 商品详情） |
| `in_stock` | boolean | 是否有货 |
| `stock` | number | 总库存 |
| `good_rate` | number | 好评率，0–1（只有京东搜索） |
| `repurchase_rate` | number | 复购率，0–1（只有 1688 搜索） |
| `min_order / unit` | number / string | 起订量和计量单位（1688 和阿里国际站） |
| `price_tiers` | {min, max, price}[] | 按数量的阶梯价，max 为 null 是「以上」（只有阿里国际站） |
| `shop.url` | string | 店铺或卖家主页链接 |
| `shop.self_operated` | boolean | 是否平台自营（只有京东） |
| `shop.years` | number | 供应商开店年数（1688 搜索和阿里国际站） |
| `shop.review_count` | number | 店铺或卖家收到的评价数 |
| `shop.good_rate` | number | 店铺或卖家好评率，0–1（eBay 和速卖通详情） |
| `shop.country` | string | 店铺或供应商所在国家 |
| `shop.on_time_rate` | number | 供应商准时交货率，0–1（只有阿里国际站详情） |
| `shop.products` | number | 店铺或卖家在售的件数 |
| `condition` | string \| null | 成色，平台上的原文 |
| `listing_type` | string | 一口价还是拍卖，例如 Buy It Now、Auction |
| `sold_at` | string \| null | 成交日期 |
| `sold` | boolean \| null | 是否已经卖出 |
| `location` | string \| null | 商品所在地 |
| `posted_at` | string \| null | 发布或上架时间 |
| `want_count` | number \| null | 想要的人数（只有闲鱼） |
| `view_count / collect_count` | number \| null | 浏览数和收藏数（只有闲鱼商品详情） |
| `sponsored` | boolean | 是不是广告位（亚马逊类目商品、速卖通和阿里国际站搜索） |
| `rank` | number | 在列表里的名次，翻页后接着往下数 |
| `bestseller_ranks` | {rank, category}[] | 各类目的畅销排名（只有亚马逊） |
| `tags` | string[] | 促销、服务或商品标签 |
| `options` | {name, values}[] | 可选规格（抖音、Etsy 和阿里国际站，不分规格给价格） |
| `attributes` | {name, value}[] | 商品参数，例如 {"name": "材质", "value": "不锈钢"} |
| `detail_images` | string[] | 详情页里的长图 |
| `videos` | string[] | 商品视频链接（Temu、速卖通和阿里国际站的商品详情） |
| `shipping` | {fee, from, text} | 运费、发货地和说明；fee 为 0 是包邮 |

## 店铺 <code>shop</code>

用到它的接口：[`alibaba1688.shops.get`](https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`alibaba1688.factories.get`](https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 卖家会员编号，可以直接传给店铺商品和工厂档案接口 |
| `platform` | string | 平台：alibaba1688 |
| `url` | string \| null | 店铺链接 |
| `name` | string \| null | 店铺名 |
| `rating` | number \| null | 服务评分，满分 5 |
| `followers` | number \| null | 粉丝数（只有店铺资料） |
| `years` | number \| null | 开店年数 |
| `badges` | string[] | 平台给的标识：超级工厂、实力商家、源头旗舰 |
| `impressions` | {name, count}[] | 买家印象标签和提到的次数 |
| `attributes` | {name, value}[] | 店铺基本信息，例如成立时间、企业面积 |
| `description` | string \| null | 工厂介绍 |
| `location / address` | string \| null | 所在城市和详细地址 |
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
| `certifications / audits` | string[] | 资质证书和第三方验厂 |
| `vat_invoice` | boolean \| null | 能不能开增值税专用发票 |
| `repurchase_rate / response_rate / fulfillment_rate` | number \| null | 回头率、响应率、履约率，0–1 |
| `rankings` | {name, rank}[] | 上了哪些榜、第几名 |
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

用到它的接口：[`douyin.xingtu.creators.followers.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.xingtu.creators.audience.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.xingtu.creators.content_mix.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`xiaohongshu.pgy.creators.followers.get`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.index.keywords.audience.get`](https://feedmcp.com/zh/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)、[`douyin.index.creators.audience.get`](https://feedmcp.com/zh/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `platform` | string | 平台 |
| `dimension` | string | 维度：gender、age、province、city、city_tier、device、interest、crowd（八大人群）、content |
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
