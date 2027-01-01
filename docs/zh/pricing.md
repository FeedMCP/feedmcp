---
title: "社媒数据 API 定价：$0.003/次起、注册送 $0.10、$10 起充支持微信与支付宝、失败不收费 | FeedMCP"
description: "FeedMCP 纯按次付费、无月费、余额永不过期、失败不收费。低至 $0.0005/条、$0.003/次起（64% 接口 ≤ $0.006/次：微博/知乎/B 站/TikTok/YouTube 搜索与抖音评论均 $0.003，小红书/公众号按上游成本透明计价 $0.03–$0.04）；注册免绑卡送 $0.10，$10 起充支持微信支付与支付宝，首充满 $25 送 $5。"
canonical: "https://feedmcp.com/zh/pricing/"
---
# 社媒数据 API 定价

纯按次付费，低至 **$0.0005/条、$0.003/次起（64% 接口 ≤ $0.006/次）**——微博/知乎/B 站/TikTok/YouTube 搜索与抖音评论/热榜均仅 **$0.003/次**（按页返回 20–50 条标准化数据，折合单条约 $0.0001），小红书/抖音主搜索/公众号按上游风控成本透明计价（$0.03–$0.04/次）。无月费、余额永不过期、**失败调用扣费 $0.00**。新用户邮箱注册即送 **$0.10 免费试用额度**（免绑卡，最多可调 33 次 `$0.003` 接口）；在线自助 **$10 起充**（支持微信支付、支付宝、信用卡、Apple Pay），单笔 $25 起多送 5%，最高送 20%；第一次单笔充值 $25 以上再送 $5。历史实付跨订单累计，每满 $100 再送 $5，可重复获得。

> **第 11 版价格** · 下方示例按基础价计算。部分接口会自动切换到更高的备用价，试用账户可能优先使用稳定线路。设置 X-Max-Price 或 MCP 的 max_price 可限制费用。未设置时，按余额和 Key 上限允许的档位自动切换，实际扣费见 meta.billing。

## 计费与免费额度速览

| 项目 | 规则与价格 |
| --- | --- |
| 主流平台基础价 | 微博/知乎/B 站全系（含搜索）**$0.003**；抖音评论/热榜/资料/巨量算数爆款搜索 **$0.003**、主搜索 **$0.03**；TikTok/YouTube/Instagram 基础 **$0.003**；小红书评论 **$0.03**、搜索 **$0.04**；公众号/视频号 **$0.03** |
| 起步价与折合单条 | 按条 **$0.0005 起**（X），按次 **$0.003 起**（**64% 接口 ≤ $0.006/次**）；每页返回 20–50 条已清洗数据，微博/知乎/B 站/抖音评论折合单条约 **$0.0001**（约千条 $0.10） |
| 免费试用 | 注册送 **$0.10**（免绑卡）：可调 33 次 `$0.003` 接口（微博、知乎、B 站、抖音评论/热榜、TikTok、YouTube），或 3 次 `$0.03` 接口（小红书评论、公众号、视频号、抖音搜索） |
| 最低起充与支付 | **$10 起充**（余额永不过期，无月费），支持微信支付、支付宝、信用卡、Apple Pay、Google Pay，付款后数秒自动到账 |
| 充值赠送 | 第一次单笔充 $25 以上额外送 **$5**；单笔 $25 起再享 **5%–20%** 阶梯赠送（如首充 $25 到账 $31.25） |
| 失败与空结果 | 平台报错、超时、对象不存在均 **$0.00**；支持单 Key 花费上限、`X-Max-Price` 单次限价、24 小时 `Idempotency-Key` 防重扣 |
| 按次基础价档位 | $0.003 / $0.006 / $0.0062 / $0.007 / $0.0079 / $0.0081 / $0.0086 / $0.0087 / $0.0093 / $0.0099 / $0.01 / $0.0116 / $0.0124 / $0.0145 / $0.0155 / $0.0159 / $0.0203 / $0.0209 / $0.0233 / $0.025 / $0.03 / $0.0355 / $0.04 / $0.0465 / $0.0543 / $0.0558 / $0.06 / $0.062 / $0.0698 / $0.0775 / $0.09 / $0.1008 / $0.22 / $0.2511（按条单价 $0.0005 / $0.0006 / $0.0038） |
| 跨平台搜索 | 16 个平台全部成功，基础价合计 $0.215，含自动备用最高 $0.455。只收成功分项。 |
| 备用线路价 | $0.05 / $0.06 / $0.07 / $0.08 / $0.09 / $0.10 / $0.11 / $0.12 / $0.15（仅高风控接口自动容灾时适用，详见下表） |

## 典型任务要花多少钱

| 常见场景 | 调用组合 | 预估花费 |
| --- | --- | --- |
| 每天自动拉 4 大热榜（微博+知乎+B 站+抖音） | `*.trends.list` × 4 | **$0.012 / 轮**（30 天约 **$0.36**） |
| B 站/微博/知乎关键词搜 1 次 + 抓 10 页评论 | `search` ($0.003) + `comments.list` × 10 | **$0.033** |
| 抖音关键词搜视频 + 抓 5 页评论 | `douyin.videos.search` + `comments.list` × 5 | **$0.045** |
| 公众号搜文章 + 读全文 + 查阅读点赞 + 读留言 | `articles.search` + `get` + `stats` + `comments.list` | **$0.12** |
| 小红书关键词搜笔记 + 导 3 页评论 | `xiaohongshu.notes.search` + `comments.list` × 3 | **$0.13** |

## 充值与满赠阶梯

在[控制台的充值页](https://feedmcp.com/zh/console/top-up/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)支持在线自助充值（最低 **$10** 起，支持微信支付、支付宝、信用卡、Apple Pay、Google Pay，付款后几秒内自动到账）；如需大额充值或发票，也可以在同一页面提交申请。

按单笔金额多送额度，单价不变。第一次单笔充值 $25 以上再送 **$5**。赠送额度永不过期，所有接口都能用，不能提现或转让。

历史实付跨订单累计，每满 $100 再送 $5，可重复获得。超出部分计入下一轮，试用金和赠送不计入实付。可与单笔赠送、首充奖励叠加。例如已实付 $25，再充 $75，单笔送 $6，累计送 $5，本次到账 $86。退款后按净实付重算。

| 单笔充值 | 多送 | 仅含单笔赠送 |
| --- | --- | --- |
| $10 – $24 | 不送 | $10 → $10 |
| $25 – $49 | +5% | $25 → $26.25 |
| $50 – $99 | +8% | $50 → $54 |
| $100 – $199 | +12% | $100 → $112 |
| $200 – $499 | +15% | $200 → $230 |
| $500 以上 | +20% | $500 → $600 |

## 计费规则

| 情况 | 收不收费 |
| --- | --- |
| 成功取到数据 | 收，按接口标价 |
| 搜索的空结果 | 收（空结果也是一个答案），小红书笔记搜索除外 |
| 热榜是空的 | 不收（说明平台这次没答上来，可以重试） |
| 其他接口没取到数据 | 不收 |
| 对象不存在、已删除 | 不收 |
| 参数错误、平台出错、超时 | 不收 |
| 用同一个 Idempotency-Key 重发 | 不重复收 |
| 列表翻页 | 每页单独收 |
| 按条计费的接口 | 按返回的条数收，每次有下限和上限 |

## 全部 311 个接口的价格

### TikTok

| 接口 | ID | 每次 |
| --- | --- | --- |
| [TikTok 视频搜索](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.videos.search` | $0.003 |
| [TikTok 视频详情](https://feedmcp.com/zh/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.videos.get` | $0.003 |
| [TikTok 视频评论](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.videos.comments.list` | $0.003 |
| [TikTok 账号资料](https://feedmcp.com/zh/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.users.get` | $0.003 |
| [TikTok 账号的视频](https://feedmcp.com/zh/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.users.videos.list` | $0.003 |
| [TikTok 热门搜索](https://feedmcp.com/zh/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.trends.list` | $0.003 |
| [TikTok 广告搜索](https://feedmcp.com/zh/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.ads.search` | $0.006 |
| [TikTok 广告详情](https://feedmcp.com/zh/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.ads.get` | $0.006 |
| [TikTok Shop 商品搜索](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.shop.products.search` | $0.006 |
| [TikTok Shop 商品详情](https://feedmcp.com/zh/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.shop.products.get` | $0.006 |
| [TikTok Shop 商品评价](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.shop.products.reviews.list` | $0.006 |
| [TikTok Shop 店铺的商品](https://feedmcp.com/zh/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.shop.sellers.products.list` | $0.006 |
| [TikTok Shop 热销榜](https://feedmcp.com/zh/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.shop.bestsellers.list` | $0.003 |
| [TikTok Shop 类目商品](https://feedmcp.com/zh/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.shop.categories.products.list` | $0.003 |
| [TikTok Shop 类目表](https://feedmcp.com/zh/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.shop.categories.list` | $0.003 |
| [TikTok Shop 带货达人](https://feedmcp.com/zh/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.shop.creators.get` | $0.003 |
| [TikTok 评论的回复](https://feedmcp.com/zh/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.videos.comments.replies.list` | $0.003 |
| [TikTok 账号搜索](https://feedmcp.com/zh/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.users.search` | $0.003 |
| [TikTok 视频字幕](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `tiktok.videos.transcript.get` | $0.006 |

### YouTube

| 接口 | ID | 每次 |
| --- | --- | --- |
| [YouTube 视频搜索](https://feedmcp.com/zh/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `youtube.videos.search` | $0.003 |
| [YouTube 视频详情](https://feedmcp.com/zh/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `youtube.videos.get` | $0.003 |
| [YouTube 视频评论](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `youtube.videos.comments.list` | $0.003 |
| [YouTube 频道资料](https://feedmcp.com/zh/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `youtube.channels.get` | $0.003 |
| [YouTube 频道的视频](https://feedmcp.com/zh/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `youtube.channels.videos.list` | $0.003 |
| [YouTube 评论的回复](https://feedmcp.com/zh/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `youtube.videos.comments.replies.list` | $0.003 |
| [YouTube 频道搜索](https://feedmcp.com/zh/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `youtube.channels.search` | $0.003 |
| [YouTube 视频字幕](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `youtube.videos.transcript.get` | $0.006 |

### Instagram

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Instagram 账号资料](https://feedmcp.com/zh/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `instagram.users.get` | $0.003 |
| [Instagram 账号的帖子](https://feedmcp.com/zh/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `instagram.users.posts.list` | $0.006 |
| [Instagram 帖子详情](https://feedmcp.com/zh/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `instagram.posts.get` | $0.006 |
| [Instagram 帖子评论](https://feedmcp.com/zh/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `instagram.posts.comments.list` | $0.006 |
| [Instagram 话题下的帖子](https://feedmcp.com/zh/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `instagram.hashtags.posts.list` | $0.006 |
| [Instagram Reels 搜索](https://feedmcp.com/zh/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `instagram.reels.search` | $0.006 |
| [Instagram 评论的回复](https://feedmcp.com/zh/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `instagram.posts.comments.replies.list` | $0.006 |
| [Instagram 账号搜索](https://feedmcp.com/zh/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `instagram.users.search` | $0.006 |
| [Instagram 视频字幕](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `instagram.posts.transcript.get` | $0.006 |

### X（Twitter）

| 接口 | ID | 每次 |
| --- | --- | --- |
| [X 帖子搜索](https://feedmcp.com/zh/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.posts.search` | $0.01 |
| [X 帖子详情](https://feedmcp.com/zh/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.posts.get` | $0.003 |
| [X 帖子的回复](https://feedmcp.com/zh/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.posts.replies.list` | $0.003 |
| [X 账号资料](https://feedmcp.com/zh/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.users.get` | $0.003 |
| [X 账号的帖子](https://feedmcp.com/zh/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.users.posts.list` | $0.003 |
| [X 热门趋势](https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.trends.list` | $0.01 |
| [X 账号的粉丝](https://feedmcp.com/zh/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.users.followers.list` | $0.003 |
| [X 账号的关注](https://feedmcp.com/zh/apis/x/users/following/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.users.following.list` | $0.003 |
| [X 帖子的转发者](https://feedmcp.com/zh/apis/x/posts/retweeters/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.posts.retweeters.list` | $0.003 |
| [X 社区资料](https://feedmcp.com/zh/apis/x/communities/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.communities.get` | $0.003 |
| [X 社区成员](https://feedmcp.com/zh/apis/x/communities/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.communities.members.list` | $0.003 |
| [X 社区的帖子](https://feedmcp.com/zh/apis/x/communities/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.communities.posts.list` | $0.003 |
| [X 列表的帖子](https://feedmcp.com/zh/apis/x/lists/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.lists.posts.list` | $0.003 |
| [X 列表的成员](https://feedmcp.com/zh/apis/x/lists/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.lists.members.list` | $0.003 |
| [X 列表的关注者](https://feedmcp.com/zh/apis/x/lists/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.lists.followers.list` | $0.003 |
| [X 帖子的引用](https://feedmcp.com/zh/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.posts.quotes.list` | $0.0005/条（每次 $0.0005–0.01） |
| [X 账号被提及](https://feedmcp.com/zh/apis/x/users/mentions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.users.mentions.list` | $0.0005/条（每次 $0.0005–0.01） |
| [X 对话串](https://feedmcp.com/zh/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.posts.thread.list` | $0.0005/条（每次 $0.0005–0.025） |
| [X 长文](https://feedmcp.com/zh/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.posts.article.get` | $0.003 |
| [X 账号搜索](https://feedmcp.com/zh/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.users.search` | $0.0006/条（每次 $0.0006–0.012） |
| [X 视频字幕](https://feedmcp.com/zh/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `x.posts.transcript.get` | $0.006 |

### Threads

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Threads 帖子搜索](https://feedmcp.com/zh/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `threads.posts.search` | $0.006 |
| [Threads 帖子详情](https://feedmcp.com/zh/apis/threads/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `threads.posts.get` | $0.006 |
| [Threads 帖子的回复](https://feedmcp.com/zh/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `threads.posts.replies.list` | $0.006 |
| [Threads 账号资料](https://feedmcp.com/zh/apis/threads/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `threads.users.get` | $0.006 |
| [Threads 账号的帖子](https://feedmcp.com/zh/apis/threads/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `threads.users.posts.list` | $0.006 |

### Telegram

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Telegram 频道资料](https://feedmcp.com/zh/apis/telegram/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `telegram.channels.get` | $0.003 |
| [Telegram 频道消息](https://feedmcp.com/zh/apis/telegram/channels/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `telegram.channels.posts.list` | $0.003 |
| [Telegram 单条消息](https://feedmcp.com/zh/apis/telegram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `telegram.posts.get` | $0.003 |

### Reddit

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Reddit 帖子搜索](https://feedmcp.com/zh/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `reddit.posts.search` | $0.006 |
| [Reddit 版块的帖子](https://feedmcp.com/zh/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `reddit.subreddits.posts.list` | $0.006 |
| [Reddit 帖子详情](https://feedmcp.com/zh/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `reddit.posts.get` | $0.006 |
| [Reddit 帖子的评论](https://feedmcp.com/zh/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `reddit.posts.comments.list` | $0.006 |
| [Reddit 版块资料](https://feedmcp.com/zh/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `reddit.subreddits.get` | $0.006 |
| [Reddit 视频字幕](https://feedmcp.com/zh/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `reddit.posts.transcript.get` | $0.006 |

### LinkedIn

| 接口 | ID | 每次 |
| --- | --- | --- |
| [LinkedIn 帖子搜索](https://feedmcp.com/zh/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `linkedin.posts.search` | $0.006 |
| [LinkedIn 帖子详情](https://feedmcp.com/zh/apis/linkedin/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `linkedin.posts.get` | $0.006 |
| [LinkedIn 个人资料](https://feedmcp.com/zh/apis/linkedin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `linkedin.users.get` | $0.006 |
| [LinkedIn 公司主页](https://feedmcp.com/zh/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `linkedin.companies.get` | $0.006 |
| [LinkedIn 公司发的帖子](https://feedmcp.com/zh/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `linkedin.companies.posts.list` | $0.006 |
| [LinkedIn 广告搜索](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `linkedin.ads.search` | $0.006 |
| [LinkedIn 广告详情](https://feedmcp.com/zh/apis/linkedin/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `linkedin.ads.get` | $0.006 |
| [LinkedIn 视频字幕](https://feedmcp.com/zh/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `linkedin.posts.transcript.get` | $0.006 |

### Facebook

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Facebook 公开主页](https://feedmcp.com/zh/apis/facebook/pages/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `facebook.pages.get` | $0.006 |
| [Facebook 主页的帖子](https://feedmcp.com/zh/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `facebook.pages.posts.list` | $0.006 |
| [Facebook 帖子详情](https://feedmcp.com/zh/apis/facebook/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `facebook.posts.get` | $0.006 |
| [Facebook 帖子的评论](https://feedmcp.com/zh/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `facebook.posts.comments.list` | $0.006 |
| [Facebook 视频字幕](https://feedmcp.com/zh/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `facebook.posts.transcript.get` | $0.006 |
| [Facebook Marketplace 搜索](https://feedmcp.com/zh/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `facebook.marketplace.products.search` | $0.006 |
| [Facebook Marketplace 商品详情](https://feedmcp.com/zh/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `facebook.marketplace.products.get` | $0.003 |

### Pinterest

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Pinterest 搜索](https://feedmcp.com/zh/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `pinterest.pins.search` | $0.006 |
| [Pinterest Pin 详情](https://feedmcp.com/zh/apis/pinterest/pins/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `pinterest.pins.get` | $0.006 |
| [Pinterest 画板里的 Pin](https://feedmcp.com/zh/apis/pinterest/boards/pins/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `pinterest.boards.pins.list` | $0.006 |

### Meta 广告库

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Meta 广告搜索](https://feedmcp.com/zh/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `meta.ads.search` | $0.006 |
| [Meta 广告主的广告](https://feedmcp.com/zh/apis/meta/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `meta.advertisers.ads.list` | $0.006 |
| [Meta 广告详情](https://feedmcp.com/zh/apis/meta/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `meta.ads.get` | $0.006 |
| [Meta 广告主搜索](https://feedmcp.com/zh/apis/meta/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `meta.advertisers.search` | $0.006 |
| [Meta 广告视频字幕](https://feedmcp.com/zh/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `meta.ads.transcript.get` | $0.006 |

### Google 广告透明中心

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Google 广告主的广告](https://feedmcp.com/zh/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google.advertisers.ads.list` | $0.006 |
| [Google 广告详情](https://feedmcp.com/zh/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google.ads.get` | $0.006 |
| [Google 广告主搜索](https://feedmcp.com/zh/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google.advertisers.search` | $0.006 |

### 小红书

| 接口 | ID | 每次 |
| --- | --- | --- |
| [小红书笔记详情](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.notes.get` | $0.03（自动选择备用线路时 $0.07 / $0.10） |
| [小红书笔记评论](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.notes.comments.list` | $0.03（自动选择备用线路时 $0.07 / $0.10） |
| [小红书博主资料](https://feedmcp.com/zh/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.users.get` | $0.03 |
| [小红书博主的笔记](https://feedmcp.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.users.notes.list` | $0.03 |
| [小红书笔记搜索](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.notes.search` | $0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12） |
| [小红书评论的回复](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.notes.comments.replies.list` | $0.03 |
| [小红书账号搜索](https://feedmcp.com/zh/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.users.search` | $0.03 |
| [蒲公英博主搜索](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.pgy.creators.search` | $0.06 |
| [蒲公英博主资料](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.pgy.creators.get` | $0.06 |
| [蒲公英博主数据概览](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.pgy.creators.metrics` | $0.06 |
| [蒲公英博主笔记表现](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.pgy.creators.performance` | $0.06 |
| [蒲公英博主每日数据](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.pgy.creators.costs.history` | $0.06 |
| [蒲公英博主粉丝画像](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.pgy.creators.followers.get` | $0.06 |
| [蒲公英博主粉丝质量](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.pgy.creators.followers.metrics` | $0.06 |
| [蒲公英博主粉丝趋势](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.pgy.creators.followers.history` | $0.06 |
| [蒲公英博主笔记案例](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.pgy.creators.notes.list` | $0.06 |
| [蒲公英相似博主](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.pgy.creators.similar.list` | $0.06 |
| [蒲公英笔记数据](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.pgy.notes.get` | $0.06 |
| [蒲公英内容广场热门笔记](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.pgy.notes.trending` | $0.06 |
| [蒲公英关键词概览](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.pgy.keywords.metrics` | $0.06 |
| [蒲公英关键词每日指数](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.pgy.keywords.history` | $0.06 |
| [蒲公英关键词关联词](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.pgy.keywords.related` | $0.06 |
| [小红书商品搜索](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.shop.products.search` | $0.025 |
| [小红书商品详情](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.shop.products.get` | $0.025 |
| [小红书商品评价](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xiaohongshu.shop.products.reviews.list` | $0.0086 |

### 抖音

| 接口 | ID | 每次 |
| --- | --- | --- |
| [抖音作品详情](https://feedmcp.com/zh/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.videos.get` | $0.003 |
| [抖音作品评论](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.videos.comments.list` | $0.003 |
| [抖音账号资料](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.users.get` | $0.003 |
| [抖音账号的作品](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.users.videos.list` | $0.003 |
| [抖音热榜](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.trends.list` | $0.003 |
| [抖音视频搜索](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.videos.search` | $0.03 |
| [抖音评论的回复](https://feedmcp.com/zh/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.videos.comments.replies.list` | $0.003 |
| [抖音账号搜索](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.users.search` | $0.003 |
| [抖音账号换星图 ID](https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.xingtu.creators.lookup` | $0.003 |
| [星图达人搜索](https://feedmcp.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.xingtu.creators.search` | $0.006 |
| [星图达人资料](https://feedmcp.com/zh/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.xingtu.creators.get` | $0.006（自动选择备用线路时 $0.07） |
| [星图达人报价](https://feedmcp.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.xingtu.creators.rates.get` | $0.06 |
| [星图达人粉丝画像](https://feedmcp.com/zh/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.xingtu.creators.followers.get` | $0.006 |
| [星图达人观众画像](https://feedmcp.com/zh/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.xingtu.creators.audience.get` | $0.006 |
| [星图达人传播数据](https://feedmcp.com/zh/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.xingtu.creators.metrics` | $0.006（自动选择备用线路时 $0.15） |
| [星图达人性价比](https://feedmcp.com/zh/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.xingtu.creators.costs.get` | $0.01 |
| [星图达人内容分布](https://feedmcp.com/zh/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.xingtu.creators.content_mix.get` | $0.006 |
| [星图达人的作品](https://feedmcp.com/zh/apis/douyin/xingtu/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.xingtu.creators.videos.list` | $0.006 |
| [星图相似达人](https://feedmcp.com/zh/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.xingtu.creators.similar.list` | $0.003 |
| [星图视频数据报告](https://feedmcp.com/zh/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.xingtu.videos.report.get` | $0.006 |
| [巨量算数关键词指数](https://feedmcp.com/zh/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.index.keywords.history` | $0.01 |
| [巨量算数关联词](https://feedmcp.com/zh/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.index.keywords.related` | $0.003 |
| [巨量算数关键词人群画像](https://feedmcp.com/zh/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.index.keywords.audience.get` | $0.003 |
| [巨量算数实时热点](https://feedmcp.com/zh/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.index.trends.list` | $0.003 |
| [巨量算数高指数视频](https://feedmcp.com/zh/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.index.videos.search` | $0.003 |
| [巨量算数达人核心指标](https://feedmcp.com/zh/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.index.creators.metrics` | $0.003 |
| [巨量算数达人粉丝画像](https://feedmcp.com/zh/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.index.creators.audience.get` | $0.003 |
| [巨量算数达人热门视频](https://feedmcp.com/zh/apis/douyin/index/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.index.creators.videos.list` | $0.003 |
| [抖音账号每日数据](https://feedmcp.com/zh/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.users.history` | $0.003 |
| [抖音商品详情](https://feedmcp.com/zh/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.shop.products.get` | $0.025 |
| [抖音商品搜索](https://feedmcp.com/zh/apis/douyin/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `douyin.shop.products.search` | $0.0124 |

### 快手

| 接口 | ID | 每次 |
| --- | --- | --- |
| [快手作品搜索](https://feedmcp.com/zh/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `kuaishou.videos.search` | $0.03 |
| [快手作品详情](https://feedmcp.com/zh/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `kuaishou.videos.get` | $0.003 |
| [快手作品评论](https://feedmcp.com/zh/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `kuaishou.videos.comments.list` | $0.003 |
| [快手账号资料](https://feedmcp.com/zh/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `kuaishou.users.get` | $0.03 |
| [快手账号的作品](https://feedmcp.com/zh/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `kuaishou.users.videos.list` | $0.03 |
| [快手热榜](https://feedmcp.com/zh/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `kuaishou.trends.list` | $0.003 |
| [快手带货榜](https://feedmcp.com/zh/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `kuaishou.shop.bestsellers.list` | $0.003 |
| [快手评论的回复](https://feedmcp.com/zh/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `kuaishou.videos.comments.replies.list` | $0.003 |
| [快手账号搜索](https://feedmcp.com/zh/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `kuaishou.users.search` | $0.03 |

### 微信公众号

| 接口 | ID | 每次 |
| --- | --- | --- |
| [公众号文章全文](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat_mp.articles.get` | $0.03（自动选择备用线路时 $0.05 / $0.06 / $0.08） |
| [公众号文章阅读数和互动](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat_mp.articles.stats` | $0.03（自动选择备用线路时 $0.05） |
| [公众号文章留言](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat_mp.articles.comments.list` | $0.03 |
| [公众号资料](https://feedmcp.com/zh/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat_mp.accounts.get` | $0.03 |
| [公众号历史文章](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat_mp.accounts.articles.list` | $0.03（自动选择备用线路时 $0.06） |
| [公众号留言的回复](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat_mp.articles.comments.replies.list` | $0.03 |
| [公众号文章搜索](https://feedmcp.com/zh/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat_mp.articles.search` | $0.03（自动选择备用线路时 $0.11） |
| [公众号主体信息](https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat_mp.accounts.owner.get` | $0.22 |

### 视频号

| 接口 | ID | 每次 |
| --- | --- | --- |
| [视频号账号资料](https://feedmcp.com/zh/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat_channels.users.get` | $0.03 |
| [视频号账号的作品](https://feedmcp.com/zh/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat_channels.users.videos.list` | $0.03 |
| [视频号作品详情](https://feedmcp.com/zh/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat_channels.videos.get` | $0.03 |
| [视频号作品评论](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat_channels.videos.comments.list` | $0.03 |
| [视频号视频搜索](https://feedmcp.com/zh/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat_channels.videos.search` | $0.03（自动选择备用线路时 $0.11） |
| [视频号评论的回复](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat_channels.videos.comments.replies.list` | $0.025 |
| [视频号直播回放](https://feedmcp.com/zh/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat_channels.users.live_replays.list` | $0.09 |

### 微信搜一搜

| 接口 | ID | 每次 |
| --- | --- | --- |
| [微信账号搜索](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat.accounts.search` | $0.03（自动选择备用线路时 $0.05） |
| [微信指数](https://feedmcp.com/zh/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat.index.history` | $0.22 |
| [微信搜一搜联想词](https://feedmcp.com/zh/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `wechat.keywords.related` | $0.22 |

### 微博

| 接口 | ID | 每次 |
| --- | --- | --- |
| [微博热搜榜](https://feedmcp.com/zh/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `weibo.trends.list` | $0.003 |
| [单条微博](https://feedmcp.com/zh/apis/weibo/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `weibo.posts.get` | $0.003 |
| [微博评论](https://feedmcp.com/zh/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `weibo.posts.comments.list` | $0.003 |
| [微博用户资料](https://feedmcp.com/zh/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `weibo.users.get` | $0.003 |
| [微博用户发的微博](https://feedmcp.com/zh/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `weibo.users.posts.list` | $0.003 |
| [微博实时搜索](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `weibo.posts.search` | $0.003 |
| [微博评论的回复](https://feedmcp.com/zh/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `weibo.comments.replies.list` | $0.003 |
| [微博账号搜索](https://feedmcp.com/zh/apis/weibo/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `weibo.users.search` | $0.003 |

### 知乎

| 接口 | ID | 每次 |
| --- | --- | --- |
| [知乎内容搜索](https://feedmcp.com/zh/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `zhihu.posts.search` | $0.003 |
| [知乎热榜](https://feedmcp.com/zh/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `zhihu.trends.list` | $0.003 |
| [知乎问题详情](https://feedmcp.com/zh/apis/zhihu/questions/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `zhihu.questions.get` | $0.003 |
| [知乎问题下的回答](https://feedmcp.com/zh/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `zhihu.questions.answers.list` | $0.003 |
| [知乎回答详情](https://feedmcp.com/zh/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `zhihu.answers.get` | $0.003 |
| [知乎回答的评论](https://feedmcp.com/zh/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `zhihu.answers.comments.list` | $0.003 |
| [知乎用户资料](https://feedmcp.com/zh/apis/zhihu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `zhihu.users.get` | $0.003 |
| [知乎用户的回答](https://feedmcp.com/zh/apis/zhihu/users/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `zhihu.users.answers.list` | $0.003 |
| [知乎评论的回复](https://feedmcp.com/zh/apis/zhihu/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `zhihu.comments.replies.list` | $0.003 |
| [知乎账号搜索](https://feedmcp.com/zh/apis/zhihu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `zhihu.users.search` | $0.003 |

### B 站

| 接口 | ID | 每次 |
| --- | --- | --- |
| [B 站视频详情](https://feedmcp.com/zh/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `bilibili.videos.get` | $0.003 |
| [B 站视频评论](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `bilibili.videos.comments.list` | $0.003 |
| [B 站 UP 主资料](https://feedmcp.com/zh/apis/bilibili/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `bilibili.users.get` | $0.003 |
| [B 站 UP 主的视频](https://feedmcp.com/zh/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `bilibili.users.videos.list` | $0.003 |
| [B 站视频搜索](https://feedmcp.com/zh/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `bilibili.videos.search` | $0.003 |
| [B 站热搜](https://feedmcp.com/zh/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `bilibili.trends.list` | $0.003 |
| [B 站评论的回复](https://feedmcp.com/zh/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `bilibili.videos.comments.replies.list` | $0.003 |
| [B 站账号搜索](https://feedmcp.com/zh/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `bilibili.users.search` | $0.003 |

### 京东

| 接口 | ID | 每次 |
| --- | --- | --- |
| [京东商品搜索](https://feedmcp.com/zh/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `jd.products.search` | $0.03 |
| [京东商品详情](https://feedmcp.com/zh/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `jd.products.get` | $0.01 |
| [京东商品各规格价格和库存](https://feedmcp.com/zh/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `jd.products.skus.list` | $0.0038/条（每次 $0.0038–0.076） |
| [京东商品评价](https://feedmcp.com/zh/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `jd.products.reviews.list` | $0.025 |
| [京东店铺的商品](https://feedmcp.com/zh/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `jd.shops.products.list` | $0.0079 |
| [京东商品详情图](https://feedmcp.com/zh/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `jd.products.images.get` | $0.025 |

### 淘宝

| 接口 | ID | 每次 |
| --- | --- | --- |
| [淘宝商品搜索](https://feedmcp.com/zh/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `taobao.products.search` | $0.0209 |
| [淘宝商品详情](https://feedmcp.com/zh/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `taobao.products.get` | $0.007 |

### 1688

| 接口 | ID | 每次 |
| --- | --- | --- |
| [1688 商品搜索](https://feedmcp.com/zh/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `alibaba1688.products.search` | $0.01 |
| [1688 商品详情](https://feedmcp.com/zh/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `alibaba1688.products.get` | $0.01 |
| [1688 商品评价](https://feedmcp.com/zh/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `alibaba1688.products.reviews.list` | $0.025 |
| [1688 以图搜货](https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `alibaba1688.products.image.search` | $0.025 |
| [1688 店铺资料](https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `alibaba1688.shops.get` | $0.006 |
| [1688 店铺的商品](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `alibaba1688.shops.products.list` | $0.025 |
| [1688 工厂搜索](https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `alibaba1688.factories.search` | $0.025 |
| [1688 工厂的商品](https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `alibaba1688.factories.products.list` | $0.0079 |
| [1688 工厂档案](https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `alibaba1688.factories.get` | $0.006 |

### 拼多多

| 接口 | ID | 每次 |
| --- | --- | --- |
| [拼多多商品搜索](https://feedmcp.com/zh/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `pinduoduo.products.search` | $0.025 |
| [拼多多百亿补贴查询](https://feedmcp.com/zh/apis/pinduoduo/products/subsidy/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `pinduoduo.products.subsidy.list` | $0.0093 |
| [拼多多店铺的商品](https://feedmcp.com/zh/apis/pinduoduo/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `pinduoduo.shops.products.list` | $0.025 |

### 闲鱼

| 接口 | ID | 每次 |
| --- | --- | --- |
| [闲鱼商品搜索](https://feedmcp.com/zh/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xianyu.products.search` | $0.025 |
| [闲鱼商品详情](https://feedmcp.com/zh/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xianyu.products.get` | $0.025 |
| [闲鱼卖家在售商品](https://feedmcp.com/zh/apis/xianyu/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xianyu.sellers.products.list` | $0.003 |
| [闲鱼热搜词](https://feedmcp.com/zh/apis/xianyu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `xianyu.trends.list` | $0.003 |

### 得物

| 接口 | ID | 每次 |
| --- | --- | --- |
| [得物商品搜索](https://feedmcp.com/zh/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `dewu.products.search` | $0.0159 |
| [得物各尺码价格](https://feedmcp.com/zh/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `dewu.products.sizes.get` | $0.003 |
| [得物商品价格](https://feedmcp.com/zh/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `dewu.products.get` | $0.025 |

### 亚马逊

| 接口 | ID | 每次 |
| --- | --- | --- |
| [亚马逊商品搜索](https://feedmcp.com/zh/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `amazon.products.search` | $0.01 |
| [亚马逊商品详情](https://feedmcp.com/zh/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `amazon.products.get` | $0.006 |
| [亚马逊商品历史价格](https://feedmcp.com/zh/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `amazon.products.price_history.get` | $0.025 |
| [亚马逊各卖家报价](https://feedmcp.com/zh/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `amazon.products.offers.list` | $0.025 |
| [亚马逊商品库存](https://feedmcp.com/zh/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `amazon.products.stock.get` | $0.0087 |
| [亚马逊卖家的商品](https://feedmcp.com/zh/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `amazon.sellers.products.list` | $0.003 |
| [亚马逊商品评价](https://feedmcp.com/zh/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `amazon.products.reviews.list` | $0.006 |
| [亚马逊畅销榜](https://feedmcp.com/zh/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `amazon.bestsellers.list` | $0.006 |
| [亚马逊类目商品](https://feedmcp.com/zh/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `amazon.categories.products.list` | $0.03 |

### eBay

| 接口 | ID | 每次 |
| --- | --- | --- |
| [eBay 商品搜索](https://feedmcp.com/zh/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ebay.products.search` | $0.006 |
| [eBay 已成交商品](https://feedmcp.com/zh/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ebay.products.sold.search` | $0.006 |
| [eBay 商品详情](https://feedmcp.com/zh/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ebay.products.get` | $0.003 |

### Etsy

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Etsy 商品搜索](https://feedmcp.com/zh/apis/etsy/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `etsy.products.search` | $0.006 |
| [Etsy 商品详情](https://feedmcp.com/zh/apis/etsy/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `etsy.products.get` | $0.006 |
| [Etsy 店铺商品](https://feedmcp.com/zh/apis/etsy/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `etsy.shops.products.list` | $0.003 |

### Temu

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Temu 商品搜索](https://feedmcp.com/zh/apis/temu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `temu.products.search` | $0.006 |
| [Temu 商品详情](https://feedmcp.com/zh/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `temu.products.get` | $0.01 |

### Shopee

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Shopee 商品搜索](https://feedmcp.com/zh/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `shopee.products.search` | $0.0099 |
| [Shopee 商品资料和规格](https://feedmcp.com/zh/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `shopee.products.get` | $0.003 |
| [Shopee 商品评价](https://feedmcp.com/zh/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `shopee.products.reviews.list` | $0.0203 |

### 速卖通

| 接口 | ID | 每次 |
| --- | --- | --- |
| [速卖通商品搜索](https://feedmcp.com/zh/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `aliexpress.products.search` | $0.006 |
| [速卖通商品详情](https://feedmcp.com/zh/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `aliexpress.products.get` | $0.006 |
| [速卖通商品评价](https://feedmcp.com/zh/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `aliexpress.products.reviews.list` | $0.006 |

### 沃尔玛

| 接口 | ID | 每次 |
| --- | --- | --- |
| [沃尔玛商品搜索](https://feedmcp.com/zh/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `walmart.products.search` | $0.006 |
| [沃尔玛商品详情](https://feedmcp.com/zh/apis/walmart/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `walmart.products.get` | $0.003 |
| [沃尔玛类目商品](https://feedmcp.com/zh/apis/walmart/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `walmart.categories.products.list` | $0.003 |
| [沃尔玛商品评价](https://feedmcp.com/zh/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `walmart.products.reviews.list` | $0.006 |

### 阿里国际站

| 接口 | ID | 每次 |
| --- | --- | --- |
| [阿里国际站商品搜索](https://feedmcp.com/zh/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `alibaba.products.search` | $0.006 |
| [阿里国际站商品详情](https://feedmcp.com/zh/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `alibaba.products.get` | $0.003 |

### Google 购物

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Google 购物搜索](https://feedmcp.com/zh/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google_shopping.products.search` | $0.003 |
| [Google 购物各店报价](https://feedmcp.com/zh/apis/google_shopping/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google_shopping.products.offers.list` | $0.003 |
| [Google 购物商品评价](https://feedmcp.com/zh/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google_shopping.products.reviews.list` | $0.003 |
| [Google 购物历史价格](https://feedmcp.com/zh/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google_shopping.products.price_history.get` | $0.003 |

### Shopify

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Shopify 店铺商品](https://feedmcp.com/zh/apis/shopify/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `shopify.shops.products.list` | $0.003 |

### Google 搜索

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Google 搜索结果](https://feedmcp.com/zh/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google_search.results.search` | $0.003 |
| [Google 相关问题和相关搜索](https://feedmcp.com/zh/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google_search.keywords.related.list` | $0.003 |
| [Google 关键词搜索量（批量）](https://feedmcp.com/zh/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google_search.keywords.volume.list` | $0.2511 |

### Google 趋势

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Google 趋势走势](https://feedmcp.com/zh/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google_trends.keywords.history.get` | $0.0062 |
| [Google 趋势对比](https://feedmcp.com/zh/apis/google_trends/keywords/compare/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google_trends.keywords.compare.list` | $0.0062 |
| [Google 搜索联想词](https://feedmcp.com/zh/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google_trends.suggestions.list` | $0.003 |
| [Google 热搜榜](https://feedmcp.com/zh/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google_trends.trending.list` | $0.003 |
| [Google 趋势分地区热度](https://feedmcp.com/zh/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google_trends.keywords.regions.list` | $0.003 |
| [Google 趋势相关词](https://feedmcp.com/zh/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `google_trends.keywords.related.list` | $0.003 |

### Similarweb

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Similarweb 网站流量](https://feedmcp.com/zh/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `similarweb.sites.get` | $0.006 |
| [Similarweb 同类网站](https://feedmcp.com/zh/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `similarweb.sites.similar.list` | $0.003 |
| [Similarweb 网站受众](https://feedmcp.com/zh/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `similarweb.sites.audience.get` | $0.006 |

### Ahrefs

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Ahrefs 网站概况](https://feedmcp.com/zh/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ahrefs.domains.get` | $0.0116 |
| [Ahrefs 外链](https://feedmcp.com/zh/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ahrefs.domains.backlinks.list` | $0.0233 |
| [Ahrefs 关键词难度](https://feedmcp.com/zh/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ahrefs.keywords.get` | $0.0124 |
| [Ahrefs 关键词建议](https://feedmcp.com/zh/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ahrefs.keywords.related.list` | $0.0086 |

### Semrush

| 接口 | ID | 每次 |
| --- | --- | --- |
| [Semrush 网站概况](https://feedmcp.com/zh/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `semrush.domains.get` | $0.0124 |
| [Semrush 关键词数据](https://feedmcp.com/zh/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `semrush.keywords.get` | $0.0124 |

### SEO 关键词和外链

| 接口 | ID | 每次 |
| --- | --- | --- |
| [网站排名的关键词](https://feedmcp.com/zh/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `seo.domains.keywords.list` | $0.1008 |
| [网站流量最多的网页](https://feedmcp.com/zh/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `seo.domains.pages.list` | $0.0698 |
| [网站的搜索竞争对手](https://feedmcp.com/zh/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `seo.domains.competitors.list` | $0.0465 |
| [和竞品的关键词差距](https://feedmcp.com/zh/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `seo.domains.keyword_gap.list` | $0.0543 |
| [外链明细](https://feedmcp.com/zh/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `seo.domains.backlinks.list` | $0.0775 |
| [链接过来的网站](https://feedmcp.com/zh/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `seo.domains.referring_domains.list` | $0.062 |
| [外链锚文本](https://feedmcp.com/zh/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `seo.domains.anchors.list` | $0.062 |
| [关键词搜索量和难度（批量）](https://feedmcp.com/zh/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `seo.keywords.metrics.list` | $0.0698 |
| [长尾关键词](https://feedmcp.com/zh/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `seo.keywords.suggestions.list` | $0.0698 |
| [AI 提问量](https://feedmcp.com/zh/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `seo.keywords.ai_volume.list` | $0.0558 |

### 网页检测

| 接口 | ID | 每次 |
| --- | --- | --- |
| [网页 SEO 体检](https://feedmcp.com/zh/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `web.pages.audit.get` | $0.003 |
| [网页测速](https://feedmcp.com/zh/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `web.pages.speed.get` | $0.0155 |

### AI 回答（GEO）

| 接口 | ID | 每次 |
| --- | --- | --- |
| [ChatGPT 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/chatgpt/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ai_answers.chatgpt.get` | $0.006 |
| [Google AI 概览的回答和来源](https://feedmcp.com/zh/apis/ai_answers/google_ai_overview/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ai_answers.google_ai_overview.get` | $0.006 |
| [Google AI 模式的回答和来源](https://feedmcp.com/zh/apis/ai_answers/google_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ai_answers.google_ai_mode.get` | $0.006 |
| [Gemini 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/gemini/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ai_answers.gemini.get` | $0.006 |
| [Perplexity 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/perplexity/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ai_answers.perplexity.get` | $0.006 |
| [Copilot 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/copilot/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ai_answers.copilot.get` | $0.006 |
| [Bing AI 模式的回答和来源](https://feedmcp.com/zh/apis/ai_answers/bing_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ai_answers.bing_ai_mode.get` | $0.003 |
| [Claude 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/claude/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ai_answers.claude.get` | $0.0145 |
| [Grok 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/grok/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ai_answers.grok.get` | $0.0081 |
| [Meta AI 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/meta_ai/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ai_answers.meta_ai.get` | $0.007 |
| [豆包的回答和来源](https://feedmcp.com/zh/apis/ai_answers/doubao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ai_answers.doubao.get` | $0.0116 |
| [DeepSeek 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/deepseek/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ai_answers.deepseek.get` | $0.0355 |
| [元宝的回答和来源](https://feedmcp.com/zh/apis/ai_answers/yuanbao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ai_answers.yuanbao.get` | $0.0355 |
| [千问的回答和来源](https://feedmcp.com/zh/apis/ai_answers/qwen/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | `ai_answers.qwen.get` | $0.0116 |

机器可读的价格表：[prices.json](https://feedmcp.com/prices.json)，或者调用 `GET https://api.feedmcp.com/v1/catalog/prices`（免费，不要 Key）。

## 常见问题

### 有免费试用吗？

注册送 $0.10，无需绑卡。按基础价可调用 33 次 $0.003 接口，或 3 次 $0.03 接口。

### 失败了收钱吗？

不收。参数错误、平台出错、超时、对象不存在都不收费，每次返回都写明扣没扣钱。

### 有月费或者订阅吗？

没有。只按调用次数收费，余额不过期。

### 怎么充值？

在[控制台的充值页](https://feedmcp.com/zh/console/top-up/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)可以直接在线自助充值（最低 $10 起，支持微信支付、支付宝、信用卡、Apple Pay、Google Pay，付款后几秒内自动到账，余额永不过期）。单笔 $25 起多送 5%，最高送 20%；第一次单笔充值 $25 以上再送 $5。历史实付跨订单累计，每满 $100 再送 $5，可重复获得。如需大额对公或开票，也可以在同页留言或写信到 support@feedmcp.com。

### 充得多有优惠吗？

有，按单笔金额多送额度，单价不变：单笔 $25 起多送 5%，最高送 20%；第一次单笔充值 $25 以上再送 $5。历史实付跨订单累计，每满 $100 再送 $5，可重复获得。赠送额度和余额一样永不过期、所有接口都能用。

### 怎么防止花超？

每把 API Key 都可以设花费上限；每次调用还可以用 `X-Max-Price` 设单次上限，价格超过就不调用。

### 价格会变吗？

调用前可以在本页或接口目录查看当前价格，并设置单次最高价。

## 热门成本对比

- [2026 主流社媒官方 API 收费标准、免费配额与限制总览（8 大平台对比）](https://feedmcp.com/zh/official-api-pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
- [X（Twitter）API 定价详解：官方 $200/月 Basic 套餐 vs FeedMCP $0.003 按次方案](https://feedmcp.com/zh/compare/x-twitter-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
- [小红书 API 方案对比：官方、爬虫、SaaS 与 FeedMCP](https://feedmcp.com/zh/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
- [小红书 API Python 实战教程（免 Cookie 导出评论 CSV）](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
- [2026 社媒数据 API 与 MCP 横向对比](https://feedmcp.com/zh/compare/best-social-media-data-apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

---

网页版: https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site

---

> 在线文档：[https://feedmcp.com/zh/pricing/](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
