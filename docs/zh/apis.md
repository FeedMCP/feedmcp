---
title: "数据接口：TikTok、YouTube、Instagram、X、小红书、抖音 | FeedMCP"
description: "311 个社媒、电商、广告、SEO 和 AI 回答接口，覆盖 TikTok、YouTube、Instagram、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Meta 广告库、Google 广告透明中心、小红书、抖音、快手、微信公众号、视频号、微信搜一搜、微博、知乎、B 站、京东、淘宝、1688、拼多多、闲鱼、得物、亚马逊、eBay、Etsy、Temu、Shopee、速卖通、沃尔玛、阿里国际站、Google 购物、Shopify、Google 搜索、Google 趋势、Similarweb、Ahrefs、Semrush、SEO 关键词和外链、网页检测、AI 回答，按次付费，失败不收费。"
canonical: "https://feedmcp.com/zh/apis/"
---
# 全部数据接口

45 个平台、311 个接口，每个都标了价格。所有接口用同一种返回格式和报错格式，按次计费，失败不收费。

不知道用哪个？在 AI 里装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)，直接说你要什么，它会自己找接口；也可以[按数据类型浏览跨平台接口（评论、字幕、热榜、广告库、达人报价）](https://feedmcp.com/zh/roles/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)。

## [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [TikTok 视频搜索](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜视频，可按相关度或最多点赞排序，可限定发布时间和地区 | $0.003 |
| [TikTok 视频详情](https://feedmcp.com/zh/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条视频的文案、话题、封面、时长、作者，以及播放、点赞、评论、分享、收藏数 | $0.003 |
| [TikTok 视频评论](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 |
| [TikTok 账号资料](https://feedmcp.com/zh/apis/tiktok/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 账号的昵称、用户名、简介、头像、认证，以及粉丝、关注、作品和获赞数 | $0.003 |
| [TikTok 账号的视频](https://feedmcp.com/zh/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个账号发过的视频，从新到旧，可翻页 | $0.003 |
| [TikTok 热门搜索](https://feedmcp.com/zh/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | TikTok 今天的热门搜索词 | $0.003 |
| [TikTok 广告搜索](https://feedmcp.com/zh/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词或广告主名字搜 TikTok 公开广告库（在欧洲投放的广告）：广告主、文案、视频、首次和最近投放日期、触达人数区间，每页 12 条 | $0.006 |
| [TikTok 广告详情](https://feedmcp.com/zh/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | TikTok 广告库里的一条广告：广告主、视频、封面、投放的国家、首次和最近投放日期、触达人数区间 | $0.006 |
| [TikTok Shop 商品搜索](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜 TikTok Shop 的商品：标题、价格、评分、评价数、销量、店铺和主图，可选国家，可往后翻页 | $0.006 |
| [TikTok Shop 商品详情](https://feedmcp.com/zh/apis/tiktok/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 TikTok Shop 商品的标题、描述、图片、价格、原价、各规格的价格和库存、销量、评分、评价数、类目，以及店铺的评分、粉丝数和总销量 | $0.006 |
| [TikTok Shop 商品评价](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个商品的买家评价：内容、星级、时间、买的规格、图片，以及是否已验证购买，每页约 10 条，可往后翻页 | $0.006 |
| [TikTok Shop 店铺的商品](https://feedmcp.com/zh/apis/tiktok/shop/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个店铺在卖的商品：标题、价格、评分、评价数、销量和主图，可按销量或上新排序，每页 20 条 | $0.006 |
| [TikTok Shop 热销榜](https://feedmcp.com/zh/apis/tiktok/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个国家站的热销商品，按累计销量从高到低，一次给整张榜（最多 50 个）：名次、标题、价格、原价、销量、评分、评价数、店铺和主图，支持墨西哥、日本和东南亚 6 国 | $0.003 |
| [TikTok Shop 类目商品](https://feedmcp.com/zh/apis/tiktok/shop/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 TikTok Shop 类目下的商品：标题、价格、原价、销量、评分、评价数、店铺和主图，可选国家站，每页 10–20 个，可往后翻页 | $0.003 |
| [TikTok Shop 类目表](https://feedmcp.com/zh/apis/tiktok/shop/categories/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | TikTok Shop 的全部一级和二级类目，约 240 个：编号、英文名、上级类目、链接和图片，编号可以直接传给类目商品接口，各国家站通用 | $0.003 |
| [TikTok Shop 带货达人](https://feedmcp.com/zh/apis/tiktok/shop/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 TikTok 达人的带货数据：粉丝数、橱窗里的商品数、累计卖出的件数、平均播放、带货类目和简介 | $0.003 |
| [TikTok 评论的回复](https://feedmcp.com/zh/apis/tiktok/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条 TikTok 评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 |
| [TikTok 账号搜索](https://feedmcp.com/zh/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词找 TikTok 账号：用户名、昵称、简介、头像、认证，以及粉丝、关注、作品和获赞数，每页 20 个 | $0.003 |
| [TikTok 视频字幕](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | TikTok 视频说了什么：全文和带时间的分段；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） | $0.006 |

## [YouTube](https://feedmcp.com/zh/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [YouTube 视频搜索](https://feedmcp.com/zh/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜视频，可限定上传时间、语言和国家 | $0.003 |
| [YouTube 视频详情](https://feedmcp.com/zh/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个视频的标题、简介、关键词、时长、频道，以及播放、点赞、评论数和发布时间 | $0.003 |
| [YouTube 视频评论](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个视频下的评论：内容、时间、评论者、点赞数和回复数，可按热门或最新排序 | $0.003 |
| [YouTube 频道资料](https://feedmcp.com/zh/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 频道的名字、简介、头像、国家、认证，以及订阅数、视频数和总播放量 | $0.003 |
| [YouTube 频道的视频](https://feedmcp.com/zh/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个频道发过的视频，从新到旧，带播放量，可翻页 | $0.003 |
| [YouTube 评论的回复](https://feedmcp.com/zh/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条 YouTube 评论下面的回复：内容、时间、回复者和点赞数，可往后翻页 | $0.003 |
| [YouTube 频道搜索](https://feedmcp.com/zh/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词找 YouTube 频道：UC 开头的频道 ID、名字、@用户名、简介、头像和订阅数，每页 20 个 | $0.003 |
| [YouTube 视频字幕](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | YouTube 视频的字幕全文和带时间的分段，可选语言；用平台自带字幕，不限视频长度 | $0.006 |

## [Instagram](https://feedmcp.com/zh/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Instagram 账号资料](https://feedmcp.com/zh/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 账号的名字、用户名、简介、头像、外链、认证，以及粉丝和关注数 | $0.003 |
| [Instagram 账号的帖子](https://feedmcp.com/zh/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个账号发过的帖子和 Reels，从新到旧，可翻页 | $0.006 |
| [Instagram 帖子详情](https://feedmcp.com/zh/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个帖子或 Reel 的文案、封面、作者，以及点赞、评论、转发和播放数 | $0.006 |
| [Instagram 帖子评论](https://feedmcp.com/zh/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个帖子下的评论：内容、时间、评论者、点赞数和回复数，可按最新或热门排序 | $0.006 |
| [Instagram 话题下的帖子](https://feedmcp.com/zh/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个话题标签下的热门或最新帖子，可翻页 | $0.006 |
| [Instagram Reels 搜索](https://feedmcp.com/zh/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜 Reels 短视频，带播放、点赞、评论和分享数 | $0.006 |
| [Instagram 评论的回复](https://feedmcp.com/zh/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条 Instagram 评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.006 |
| [Instagram 账号搜索](https://feedmcp.com/zh/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词找 Instagram 账号：用户名、名字、头像、认证和是否私密，一次约 50 个，没有下一页 | $0.006 |
| [Instagram 视频字幕](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | Instagram Reel 或视频帖说了什么：全文和带时间的分段；AI 转写，只做 2 分钟以内的视频 | $0.006 |

## [X（Twitter）](https://feedmcp.com/zh/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [X 帖子搜索](https://feedmcp.com/zh/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜帖子，可看热门或最新，带浏览、点赞、转发、回复和收藏数 | $0.01 |
| [X 帖子详情](https://feedmcp.com/zh/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条帖子的正文、图片、作者，以及浏览、点赞、转发、引用、回复和收藏数 | $0.003 |
| [X 帖子的回复](https://feedmcp.com/zh/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条帖子下的回复：内容、时间、回复者、点赞数和回复数 | $0.003 |
| [X 账号资料](https://feedmcp.com/zh/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 账号的名字、用户名、简介、头像、网站、认证类型，以及粉丝、关注和发帖数 | $0.003 |
| [X 账号的帖子](https://feedmcp.com/zh/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个账号发过的帖子，从新到旧，带互动数，可翻页 | $0.003 |
| [X 热门趋势](https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个国家（或全球）此刻的 X 热门趋势，按排名返回最多 10 条 | $0.01 |
| [X 账号的粉丝](https://feedmcp.com/zh/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 关注这个账号的人：用户名、名字、简介、头像、认证，以及他们的粉丝数和关注数，每页约 70 个，从新到旧 | $0.003 |
| [X 账号的关注](https://feedmcp.com/zh/apis/x/users/following/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 这个账号关注的人：用户名、名字、简介、头像、粉丝数和发帖数，每页约 70 个 | $0.003 |
| [X 帖子的转发者](https://feedmcp.com/zh/apis/x/posts/retweeters/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 转发了这条帖子的账号：用户名、名字、粉丝数和发帖数，可往后翻页 | $0.003 |
| [X 社区资料](https://feedmcp.com/zh/apis/x/communities/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 X 社区的名字、介绍、横幅、主题、成员数和社区规则 | $0.003 |
| [X 社区成员](https://feedmcp.com/zh/apis/x/communities/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个社区的成员（第一批，约 20 个）：用户名、名字、头像、认证 | $0.003 |
| [X 社区的帖子](https://feedmcp.com/zh/apis/x/communities/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个社区里的帖子，按热门或最新，带浏览、点赞、回复、转发和引用数，可往后翻页 | $0.003 |
| [X 列表的帖子](https://feedmcp.com/zh/apis/x/lists/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个列表（List）里所有成员发的帖子，从新到旧，每页约 100 条，可往后翻页 | $0.003 |
| [X 列表的成员](https://feedmcp.com/zh/apis/x/lists/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个列表里收了哪些账号：用户名、名字、简介、粉丝数和发帖数，每页约 20 个 | $0.003 |
| [X 列表的关注者](https://feedmcp.com/zh/apis/x/lists/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 关注了这个列表的账号：用户名、名字、粉丝数和发帖数，每页约 20 个 | $0.003 |
| [X 帖子的引用](https://feedmcp.com/zh/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 引用了这条帖子的帖子：正文、作者、时间，以及浏览、点赞、回复、转发数，每页约 20 条，从新到旧 | $0.0005/条（每次 $0.0005–0.01） |
| [X 账号被提及](https://feedmcp.com/zh/apis/x/users/mentions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 提到这个账号的帖子：正文、作者、时间和互动数，每页约 20 条，从新到旧 | $0.0005/条（每次 $0.0005–0.01） |
| [X 对话串](https://feedmcp.com/zh/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条帖子所在的整个对话：它回复的上文和下面的回复，每页条数由 X 决定（常见 20–40 条，最多 50 条） | $0.0005/条（每次 $0.0005–0.025） |
| [X 长文](https://feedmcp.com/zh/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条帖子附带的 X 长文（Article）：标题、全文、封面、作者，以及浏览、点赞、回复和引用数 | $0.003 |
| [X 账号搜索](https://feedmcp.com/zh/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词找 X 账号：用户名、名字、简介、头像、认证、粉丝数和发帖数，每页约 20 个 | $0.0006/条（每次 $0.0006–0.012） |
| [X 视频字幕](https://feedmcp.com/zh/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | X 帖子里的视频说了什么，全文；AI 转写，只做 2 分钟以内的视频 | $0.006 |

## [Threads](https://feedmcp.com/zh/apis/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Threads 帖子搜索](https://feedmcp.com/zh/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜帖子，带点赞、回复、转发和引用数 | $0.006 |
| [Threads 帖子详情](https://feedmcp.com/zh/apis/threads/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条帖子的正文、图片、作者，以及点赞、回复、转发和引用数 | $0.006 |
| [Threads 帖子的回复](https://feedmcp.com/zh/apis/threads/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条帖子下的第一批回复：内容、时间、回复者和点赞数 | $0.006 |
| [Threads 账号资料](https://feedmcp.com/zh/apis/threads/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 账号的名字、用户名、简介、头像、认证和粉丝数 | $0.006 |
| [Threads 账号的帖子](https://feedmcp.com/zh/apis/threads/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个账号最近发的帖子（一次给全，通常 15–30 条），带点赞、回复、转发和引用数 | $0.006 |

## [Telegram](https://feedmcp.com/zh/apis/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Telegram 频道资料](https://feedmcp.com/zh/apis/telegram/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 公开频道的名字、简介、头像、认证，以及订阅数和图片、视频、链接数 | $0.003 |
| [Telegram 频道消息](https://feedmcp.com/zh/apis/telegram/channels/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 公开频道的消息，从新到旧，带浏览量和表情回应数，可往前翻页 | $0.003 |
| [Telegram 单条消息](https://feedmcp.com/zh/apis/telegram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 公开频道里的一条消息：正文、图片或视频、浏览量和表情回应 | $0.003 |

## [Reddit](https://feedmcp.com/zh/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Reddit 帖子搜索](https://feedmcp.com/zh/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 全站按关键词搜帖子，带得分、评论数和所在版块，可按时间和热度排序 | $0.006 |
| [Reddit 版块的帖子](https://feedmcp.com/zh/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个版块的帖子，可按热门、最新、得分和上升排序，带得分和评论数 | $0.006 |
| [Reddit 帖子详情](https://feedmcp.com/zh/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个帖子的标题、正文、作者、版块、得分、点赞比例和评论数 | $0.006 |
| [Reddit 帖子的评论](https://feedmcp.com/zh/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个帖子下的一级评论：内容、时间、作者和得分，可往后翻页 | $0.006 |
| [Reddit 版块资料](https://feedmcp.com/zh/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个版块的介绍、图标、创建时间和每周活跃人数 | $0.006 |
| [Reddit 视频字幕](https://feedmcp.com/zh/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | Reddit 帖子里的视频说了什么，全文；用 Reddit 给自己托管的视频生成的字幕 | $0.006 |

## [LinkedIn](https://feedmcp.com/zh/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [LinkedIn 帖子搜索](https://feedmcp.com/zh/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词找公开帖子，带作者、时间、点赞和评论数；结果来自搜索引擎收录的 LinkedIn 页面 | $0.006 |
| [LinkedIn 帖子详情](https://feedmcp.com/zh/apis/linkedin/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条公开帖子的正文、作者、时间、点赞和评论数；视频帖带字幕 | $0.006 |
| [LinkedIn 个人资料](https://feedmcp.com/zh/apis/linkedin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个人的公开资料：名字、头像、地区、简介、关注人数，以及工作经历和教育 | $0.006 |
| [LinkedIn 公司主页](https://feedmcp.com/zh/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 公司的介绍、行业、规模、总部、官网、关注人数和员工数 | $0.006 |
| [LinkedIn 公司发的帖子](https://feedmcp.com/zh/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 公司主页最近发的帖子：正文、时间和链接，每页 10 条，可往后翻页 | $0.006 |
| [LinkedIn 广告搜索](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词或公司搜 LinkedIn 广告库：广告主、文案、标题、图片视频、广告类型和出资方，每页 24 条；可按国家筛选 | $0.006 |
| [LinkedIn 广告详情](https://feedmcp.com/zh/apis/linkedin/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | LinkedIn 广告库里的一条广告：广告主、文案、标题、图片视频、落地页、广告类型、出资方，以及有的话投放日期和展示量 | $0.006 |
| [LinkedIn 视频字幕](https://feedmcp.com/zh/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | LinkedIn 帖子里的视频说了什么，全文；只在 LinkedIn 自己给视频生成了字幕时才有 | $0.006 |

## [Facebook](https://feedmcp.com/zh/apis/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Facebook 公开主页](https://feedmcp.com/zh/apis/facebook/pages/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 公开主页的名字、头像、简介、类别、官网、粉丝数和点赞数 | $0.006 |
| [Facebook 主页的帖子](https://feedmcp.com/zh/apis/facebook/pages/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 公开主页发的帖子：正文、时间、表情回应、评论、分享和播放数，每页 3 条，可往后翻页 | $0.006 |
| [Facebook 帖子详情](https://feedmcp.com/zh/apis/facebook/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条公开帖子的正文、图片、作者、时间，以及表情回应、评论、分享和播放数 | $0.006 |
| [Facebook 帖子的评论](https://feedmcp.com/zh/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条公开帖子下的评论：内容、时间、评论者、表情回应和回复数，每页 10 条 | $0.006 |
| [Facebook 视频字幕](https://feedmcp.com/zh/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | Facebook 视频帖或 Reel 说了什么，全文；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） | $0.006 |
| [Facebook Marketplace 搜索](https://feedmcp.com/zh/apis/facebook/marketplace/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词和城市搜 Facebook Marketplace 的二手商品：标题、价格、所在城市、发布时间和主图，每页 20 个，可往后翻页 | $0.006 |
| [Facebook Marketplace 商品详情](https://feedmcp.com/zh/apis/facebook/marketplace/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 Facebook Marketplace 商品的标题、描述、价格、成色、所在城市、发布时间、是否已卖出、交付方式、参数、图片和卖家评分 | $0.003 |

## [Pinterest](https://feedmcp.com/zh/apis/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Pinterest 搜索](https://feedmcp.com/zh/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜 Pin：标题、描述、图片和发布者，可往后翻页 | $0.006 |
| [Pinterest Pin 详情](https://feedmcp.com/zh/apis/pinterest/pins/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 Pin 的标题、描述、图片、外链、发布者，以及收藏、转存、评论和分享数 | $0.006 |
| [Pinterest 画板里的 Pin](https://feedmcp.com/zh/apis/pinterest/boards/pins/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个画板里的 Pin：标题、描述、图片、发布者和收藏数，可往后翻页 | $0.006 |

## [Meta 广告库](https://feedmcp.com/zh/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Meta 广告搜索](https://feedmcp.com/zh/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜 Meta 广告库（Facebook、Instagram 等）里的广告：广告主、文案、图片视频、落地页、投放起止日期和投放平台，每页 30 条 | $0.006 |
| [Meta 广告主的广告](https://feedmcp.com/zh/apis/meta/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个广告主（Facebook 主页）在 Meta 广告库里的广告：文案、图片视频、落地页、投放起止日期和投放平台，每页 30 条 | $0.006 |
| [Meta 广告详情](https://feedmcp.com/zh/apis/meta/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | Meta 广告库里的一条广告：广告主、文案、标题、图片视频、落地页、投放起止日期、投放平台和是否还在投放 | $0.006 |
| [Meta 广告主搜索](https://feedmcp.com/zh/apis/meta/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按名字找广告主（Facebook 主页）：主页 ID、名字、类别、点赞数、认证和关联的 Instagram，每次最多 15 个 | $0.006 |
| [Meta 广告视频字幕](https://feedmcp.com/zh/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | Meta 广告库里一条视频广告说了什么，全文；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） | $0.006 |

## [Google 广告透明中心](https://feedmcp.com/zh/apis/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Google 广告主的广告](https://feedmcp.com/zh/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | Google 广告透明中心里一个广告主的广告：格式（文字、图片、视频）、首次和最近投放时间、预览图，每页 40 条；可按国家和格式筛选 | $0.006 |
| [Google 广告详情](https://feedmcp.com/zh/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | Google 广告透明中心里的一条广告：标题、描述、图片、格式、投放的国家，以及首次和最近投放时间 | $0.006 |
| [Google 广告主搜索](https://feedmcp.com/zh/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按名字找 Google 广告透明中心里的广告主：广告主 ID、名字、所在国家和大约有多少条广告，每次最多 10 个 | $0.006 |

## [小红书](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [小红书笔记详情](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一篇笔记的标题、正文、话题、封面、作者，以及点赞、收藏、评论、分享数 | $0.03（自动选择备用线路时 $0.07 / $0.10） |
| [小红书笔记评论](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一篇笔记下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.03（自动选择备用线路时 $0.07 / $0.10） |
| [小红书博主资料](https://feedmcp.com/zh/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 博主的昵称、小红书号、简介、头像，以及粉丝、关注、获赞与收藏数 | $0.03 |
| [小红书博主的笔记](https://feedmcp.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个博主发过的笔记，从新到旧，可翻页 | $0.03 |
| [小红书笔记搜索](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜笔记，可按综合、最新、最多点赞排序，可限定发布时间 | $0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12） |
| [小红书评论的回复](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条小红书评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.03 |
| [小红书账号搜索](https://feedmcp.com/zh/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词找小红书账号：用户 ID、小红书号、昵称、简介、头像、认证和粉丝数，每页 20 个 | $0.03 |
| [蒲公英博主搜索](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 在蒲公英按笔记内容或昵称找博主：粉丝数、图文和视频报价、阅读和互动中位数、阅读成本、视频完播率、粉丝增长，每页 20 个 | $0.06 |
| [蒲公英博主资料](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个博主在蒲公英上的资料：昵称、小红书号、地区、标签、粉丝数、获赞与收藏、商业笔记数、图文和视频报价、签约机构 | $0.06 |
| [蒲公英博主数据概览](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 蒲公英给一个博主的核心数据：曝光、阅读和互动中位数，图文和视频的预估 CPM、CPE、阅读成本，30 天粉丝增长率和回复率 | $0.06 |
| [蒲公英博主笔记表现](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个博主近 30 天笔记的表现：曝光、阅读、互动、点赞、收藏、评论、分享的中位数，互动率、视频完播率、图文 3 秒阅读率，以及百赞和千赞比例 | $0.06 |
| [蒲公英博主每日数据](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个博主最近 30 天每天的曝光、阅读、互动，以及 CPM、CPE、CPV | $0.06 |
| [蒲公英博主粉丝画像](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个博主粉丝的分布：性别、年龄、省份、城市、设备和兴趣，每项带占比 | $0.06 |
| [蒲公英博主粉丝质量](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个博主近 30 天的涨粉、活跃粉丝、互动粉丝、阅读粉丝和购买粉丝的人数和占比 | $0.06 |
| [蒲公英博主粉丝趋势](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个博主最近 30 天每天的粉丝数 | $0.06 |
| [蒲公英博主笔记案例](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个博主的 8 篇笔记（最新、阅读最多或互动最多），带蒲公英给的曝光、阅读、互动和收藏数，以及合作品牌 | $0.06 |
| [蒲公英相似博主](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 蒲公英推荐的和这个博主相似的博主：粉丝数和图文、视频报价，每页 4 个 | $0.06 |
| [蒲公英笔记数据](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 蒲公英给品牌看的一篇笔记的数据：标题、正文、曝光、阅读、点赞、收藏、评论、分享 | $0.06 |
| [蒲公英内容广场热门笔记](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 蒲公英内容广场的热门笔记榜：小红书热门、产品种草、电商推广、蒲公英合作等 8 个榜，近 3–30 天，带阅读、点赞、收藏、评论数 | $0.06 |
| [蒲公英关键词概览](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个关键词在小红书近 30 天的搜索指数、笔记数、创作者数、曝光、阅读、互动，以及和上个周期比的变化 | $0.06 |
| [蒲公英关键词每日指数](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个关键词最近约 3 个月每天的搜索指数、笔记数、创作者数、曝光、阅读和互动 | $0.06 |
| [蒲公英关键词关联词](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 用户搜这个词之前和之后还搜了什么：每个词的搜索指数，用来扩选题。冷门词可能没有关联词，这时返回空列表、不扣费 | $0.06 |
| [小红书商品搜索](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜小红书商城的商品：标题、售价、原价、销量、是否有货、店铺和主图，每页约 20 个，可往后翻页 | $0.025 |
| [小红书商品详情](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个小红书商品的标题、售价、原价、销量、各规格的价格和有没有货、商品参数、主图和详情图、优惠，以及店铺评分和总销量 | $0.025 |
| [小红书商品评价](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个小红书商品的买家评价：内容、星级、日期、买的规格、图片、印象标签、点赞数和回复数，每页 20 条，可往后翻页 | $0.0086 |

## [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [抖音作品详情](https://feedmcp.com/zh/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个作品的文案、话题、封面、时长、作者，以及播放、点赞、评论、分享、收藏数 | $0.003 |
| [抖音作品评论](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个作品下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 |
| [抖音账号资料](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 账号的昵称、抖音号、简介、头像、认证，以及粉丝、关注、作品、获赞数 | $0.003 |
| [抖音账号的作品](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个账号发过的作品，从新到旧，可翻页 | $0.003 |
| [抖音热榜](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 抖音热榜此刻的热点词：排名、热度和标签 | $0.003 |
| [抖音视频搜索](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜视频，可按综合、最多点赞、最新发布排序，可限定发布时间 | $0.03 |
| [抖音评论的回复](https://feedmcp.com/zh/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条抖音评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 |
| [抖音账号搜索](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词找抖音账号：sec_user_id、昵称、头像，以及粉丝、获赞和作品数，每页 30 个 | $0.003 |
| [抖音账号换星图 ID](https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 用抖音账号的 sec_user_id（或主页链接）查它在星图上的达人 ID，星图类接口都要这个 ID | $0.003 |
| [星图达人搜索](https://feedmcp.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 在星图达人广场按昵称或内容找达人：粉丝数、报价、预期播放、互动率、完播率、CPM 和星图指数，每页 20 个，可按粉丝数筛选 | $0.006 |
| [星图达人资料](https://feedmcp.com/zh/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个星图达人的昵称、头像、性别、地区、粉丝数、内容标签，以及对应的抖音账号 | $0.006（自动选择备用线路时 $0.07） |
| [星图达人报价](https://feedmcp.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个达人在星图上每种合作的报价：植入视频、定制视频、短剧、共创等，含原价和结算方式（人民币） | $0.06 |
| [星图达人粉丝画像](https://feedmcp.com/zh/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个达人粉丝的分布：性别、年龄、省份、城市、城市等级、设备品牌、兴趣和八大人群，每项带人数和占比 | $0.006 |
| [星图达人观众画像](https://feedmcp.com/zh/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 看过这个达人作品的观众分布：性别、年龄、地域、城市等级、设备、兴趣和八大人群 | $0.006 |
| [星图达人传播数据](https://feedmcp.com/zh/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个达人近期作品的播放中位数、平均点赞评论分享、互动率、完播率、平均观看时长，以及预估 CPM 和 CPE | $0.006（自动选择备用线路时 $0.15） |
| [星图达人性价比](https://feedmcp.com/zh/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 星图对一个达人的预估播放量和预估 CPM、CPE（21-60 秒和 60 秒以上视频，人民币） | $0.01 |
| [星图达人内容分布](https://feedmcp.com/zh/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个达人近期作品都是什么内容：每个内容类型的作品数和占比 | $0.006 |
| [星图达人的作品](https://feedmcp.com/zh/apis/douyin/xingtu/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个达人的作品，带星图给的播放量、点赞、评论、完播率和互动率，每页 20 条 | $0.006 |
| [星图相似达人](https://feedmcp.com/zh/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 星图推荐的和这个达人内容相近的达人：粉丝数、预期播放、星图指数和 CPM | $0.003 |
| [星图视频数据报告](https://feedmcp.com/zh/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 星图对一条抖音视频的数据：播放量、点赞、评论、分享、收藏、完播率、互动率和时长 | $0.006 |
| [巨量算数关键词指数](https://feedmcp.com/zh/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 1–5 个关键词在抖音每天的综合指数和搜索指数，默认最近 30 天，可限定省份。只有巨量算数收录的词才有数据，搜索量很小的长尾词查不到 | $0.01 |
| [巨量算数关联词](https://feedmcp.com/zh/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 和一个关键词关联最强的词（按周算）：关联度排名、搜索指数和关联度变化。只有巨量算数收录的词才有数据，搜索量很小的长尾词查不到 | $0.003 |
| [巨量算数关键词人群画像](https://feedmcp.com/zh/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 在抖音搜和看这个关键词的人：年龄、性别、省份、城市、城市等级和兴趣分布，每项带占比和 TGI | $0.003 |
| [巨量算数实时热点](https://feedmcp.com/zh/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 巨量算数的实时热点榜或上升最快的热点榜，约 30 条：热点、热度指数和分类 | $0.003 |
| [巨量算数高指数视频](https://feedmcp.com/zh/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 巨量算数为一个关键词推荐的高指数视频：文案、作者、点赞、指数、时长，可只看低粉爆款、高完播、高涨粉或高点赞的 | $0.003 |
| [巨量算数达人核心指标](https://feedmcp.com/zh/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个达人近 7 天和近 30 天平均每天的点赞、涨粉、分享和评论，以及环比变化 | $0.003 |
| [巨量算数达人粉丝画像](https://feedmcp.com/zh/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个达人粉丝的性别、年龄、省份、城市、城市等级、设备品牌、设备价格和兴趣，每项带占比和 TGI | $0.003 |
| [巨量算数达人热门视频](https://feedmcp.com/zh/apis/douyin/index/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个达人在一段时间（最多 30 天）里的热门视频，可按点赞、评论、分享、涨粉、指数或发布时间排，每类 12 条 | $0.003 |
| [抖音账号每日数据](https://feedmcp.com/zh/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个抖音账号最近一段时间每天新增的点赞、作品、评论或分享数 | $0.003 |
| [抖音商品详情](https://feedmcp.com/zh/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个抖音商城商品的标题、售价、原价、销量、规格选项、商品参数、主图和详情图、运费、服务保障和店铺 | $0.025 |
| [抖音商品搜索](https://feedmcp.com/zh/apis/douyin/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜抖音商城商品：标题、价格、主图、店铺和搜索名次，平台给出时还有近 30 天销量、好评率和类目。只有第一页，约 10–30 个 | $0.0124 |

## [快手](https://feedmcp.com/zh/apis/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [快手作品搜索](https://feedmcp.com/zh/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜快手作品，带播放、点赞和评论数 | $0.03 |
| [快手作品详情](https://feedmcp.com/zh/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条作品的文案、封面、时长、作者，以及播放、点赞、评论、分享和收藏数 | $0.003 |
| [快手作品评论](https://feedmcp.com/zh/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条作品下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 |
| [快手账号资料](https://feedmcp.com/zh/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 账号的昵称、快手号、简介、头像、认证，以及粉丝、关注、作品和获赞数 | $0.03 |
| [快手账号的作品](https://feedmcp.com/zh/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个账号发过的作品，从新到旧，带播放量，可翻页 | $0.03 |
| [快手热榜](https://feedmcp.com/zh/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 快手此刻的热榜词和热度 | $0.003 |
| [快手带货榜](https://feedmcp.com/zh/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 快手此刻的热销商品榜，一次给整张榜（最多 50 个）：名次、标题、价格、人气值、好评率、店铺 ID 和主图 | $0.003 |
| [快手评论的回复](https://feedmcp.com/zh/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条快手评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 |
| [快手账号搜索](https://feedmcp.com/zh/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词找快手账号：数字用户 ID、昵称、头像、简介、认证，以及粉丝和作品数，每页 20 个 | $0.03 |

## [微信公众号](https://feedmcp.com/zh/apis/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [公众号文章全文](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一篇公众号文章的标题、公众号、作者、发布时间、封面、摘要和正文 | $0.03（自动选择备用线路时 $0.05 / $0.06 / $0.08） |
| [公众号文章阅读数和互动](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一篇公众号文章的阅读数、点赞数、在看数、分享数、收藏数和评论数 | $0.03（自动选择备用线路时 $0.05） |
| [公众号文章留言](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一篇公众号文章下的精选留言：内容、时间、留言者和点赞数 | $0.03 |
| [公众号资料](https://feedmcp.com/zh/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 公众号的名称、简介、头像和认证主体 | $0.03 |
| [公众号历史文章](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个公众号发过的文章：标题、链接、封面、摘要、发布时间，从新到旧，可翻页 | $0.03（自动选择备用线路时 $0.06） |
| [公众号留言的回复](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 公众号文章里一条留言下面的回复（包括作者回复）：内容、时间和回复者 | $0.03 |
| [公众号文章搜索](https://feedmcp.com/zh/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 通过微信搜一搜按关键词搜公众号文章：标题、摘要、公众号、发布时间、封面和链接，可按最新、最热排序和限定发布时间，可往后翻页 | $0.03（自动选择备用线路时 $0.11） |
| [公众号主体信息](https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个公众号的注册主体：公司名、主体类型、注册国家、认证状态和日期、注册时间，以及授权的第三方服务 | $0.22 |

## [视频号](https://feedmcp.com/zh/apis/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [视频号账号资料](https://feedmcp.com/zh/apis/wechat_channels/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 视频号的名字、简介、头像、地区、认证和作品数 | $0.03 |
| [视频号账号的作品](https://feedmcp.com/zh/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个视频号发过的作品，从新到旧，带点赞、收藏、转发和评论数，可翻页 | $0.03 |
| [视频号作品详情](https://feedmcp.com/zh/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条作品的文案、封面、时长、作者，以及点赞、收藏、转发和评论数 | $0.03 |
| [视频号作品评论](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条作品下的评论：内容、时间、评论者、地区和点赞数，可翻页 | $0.03 |
| [视频号视频搜索](https://feedmcp.com/zh/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 通过微信搜一搜按关键词搜视频号视频：文案、作者、发布时间、时长、封面，可按最新、最热、发布时间和时长筛选，可往后翻页 | $0.03（自动选择备用线路时 $0.11） |
| [视频号评论的回复](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条视频号评论下面的回复：内容、时间、回复者和点赞数，可往后翻页 | $0.025 |
| [视频号直播回放](https://feedmcp.com/zh/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个视频号的直播回放：标题、开播时间、时长、封面，以及点赞、评论、转发和收藏数，可往后翻页 | $0.09 |

## [微信搜一搜](https://feedmcp.com/zh/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [微信账号搜索](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 通过微信搜一搜按关键词找公众号、服务号、视频号和小程序：原始 ID、微信号、名字、简介、头像、认证主体和账号类型，可只看其中一类 | $0.03（自动选择备用线路时 $0.05） |
| [微信指数](https://feedmcp.com/zh/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个关键词最近 30 天每天的微信指数（微信对这个词在搜索、文章、朋友圈等处热度的综合评分） | $0.22 |
| [微信搜一搜联想词](https://feedmcp.com/zh/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 在微信搜一搜里输入一个词时下拉框给出的联想词，约 10 个，按显示顺序 | $0.22 |

## [微博](https://feedmcp.com/zh/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [微博热搜榜](https://feedmcp.com/zh/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 微博热搜榜此刻的前 50 条：排名、热度和标签，可按实时、社会、文娱、科技、生活、体育、游戏分类看 | $0.003 |
| [单条微博](https://feedmcp.com/zh/apis/weibo/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条微博的全文、发布时间、作者，以及转发、评论、点赞数 | $0.003 |
| [微博评论](https://feedmcp.com/zh/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条微博下的评论：内容、时间、评论者、点赞数，可翻页 | $0.003 |
| [微博用户资料](https://feedmcp.com/zh/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 用户的昵称、简介、头像、认证，以及粉丝、关注、微博数 | $0.003 |
| [微博用户发的微博](https://feedmcp.com/zh/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个用户发过的微博，从新到旧，可翻页 | $0.003 |
| [微博实时搜索](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜最新的微博，可翻页 | $0.003 |
| [微博评论的回复](https://feedmcp.com/zh/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条微博评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 |
| [微博账号搜索](https://feedmcp.com/zh/apis/weibo/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词找微博账号：UID、昵称、头像、主页链接和粉丝数，每页 20 个 | $0.003 |

## [知乎](https://feedmcp.com/zh/apis/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [知乎内容搜索](https://feedmcp.com/zh/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜知乎的回答和文章，带赞同和评论数 | $0.003 |
| [知乎热榜](https://feedmcp.com/zh/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 知乎此刻的热榜问题和热度 | $0.003 |
| [知乎问题详情](https://feedmcp.com/zh/apis/zhihu/questions/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个问题的标题、描述、话题，以及回答数、关注数、浏览量和评论数 | $0.003 |
| [知乎问题下的回答](https://feedmcp.com/zh/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个问题下的回答：全文、作者、赞同、评论和收藏数，可按默认或时间排序 | $0.003 |
| [知乎回答详情](https://feedmcp.com/zh/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个回答的全文、作者、所属问题、发布和更新时间 | $0.003 |
| [知乎回答的评论](https://feedmcp.com/zh/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个回答下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 |
| [知乎用户资料](https://feedmcp.com/zh/apis/zhihu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 用户的名字、一句话介绍、头像、认证，以及粉丝、回答、文章数和获赞数 | $0.003 |
| [知乎用户的回答](https://feedmcp.com/zh/apis/zhihu/users/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个用户写过的回答，从新到旧，带赞同和评论数，可翻页 | $0.003 |
| [知乎评论的回复](https://feedmcp.com/zh/apis/zhihu/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条知乎评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 |
| [知乎账号搜索](https://feedmcp.com/zh/apis/zhihu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词找知乎账号：用户 ID、名字、一句话介绍、头像，以及关注者、获赞、回答和文章数，每页 20 个 | $0.003 |

## [B 站](https://feedmcp.com/zh/apis/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [B 站视频详情](https://feedmcp.com/zh/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个视频的标题、简介、封面、时长、UP 主，以及播放、点赞、投币、收藏、弹幕、评论数 | $0.003 |
| [B 站视频评论](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 |
| [B 站 UP 主资料](https://feedmcp.com/zh/apis/bilibili/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | UP 主的昵称、签名、头像、认证和等级 | $0.003 |
| [B 站 UP 主的视频](https://feedmcp.com/zh/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 UP 主发过的视频，从新到旧，可翻页 | $0.003 |
| [B 站视频搜索](https://feedmcp.com/zh/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜视频，可按综合、最多播放、最新发布排序 | $0.003 |
| [B 站热搜](https://feedmcp.com/zh/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | B 站此刻的热门搜索词 | $0.003 |
| [B 站评论的回复](https://feedmcp.com/zh/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一条B 站评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 |
| [B 站账号搜索](https://feedmcp.com/zh/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词找B 站账号：UID、昵称、头像和粉丝数，每页 20 个 | $0.003 |

## [京东](https://feedmcp.com/zh/apis/jd/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [京东商品搜索](https://feedmcp.com/zh/apis/jd/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜京东商品：标题、价格、评价数、好评率、店铺、是否自营、促销和主图，每页 20 个，可往后翻页 | $0.03 |
| [京东商品详情](https://feedmcp.com/zh/apis/jd/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个京东商品的标题、价格、品牌、是否有货、店铺、是不是京东自营、各规格的商品 ID 和图片、型号条码等参数，多数还带评价数、好评率和服务保障 | $0.01 |
| [京东商品各规格价格和库存](https://feedmcp.com/zh/apis/jd/products/skus/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个京东商品的每个规格（SKU）各一条：规格名、价格、秒杀或补贴价、有没有货、库存、限购、配送时效、图片和店铺。按返回的规格数计费 | $0.0038/条（每次 $0.0038–0.076） |
| [京东商品评价](https://feedmcp.com/zh/apis/jd/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个京东商品的买家评价：内容、星级、时间、买的规格、图片、视频和追评，可只看好评、差评、有图或有追评的，每页约 10 条，可往后翻页 | $0.025 |
| [京东店铺的商品](https://feedmcp.com/zh/apis/jd/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一家京东店铺在卖的全部商品：标题、链接、主图、店铺名和是不是自营，新上架的在前，每页约 20 个，可往后翻页。不含价格，要价格请拿 id 查京东商品详情 | $0.0079 |
| [京东商品详情图](https://feedmcp.com/zh/apis/jd/products/images/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个京东商品详情页里的全部长图，按页面顺序给出图片链接，一次给全 | $0.025 |

## [淘宝](https://feedmcp.com/zh/apis/taobao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [淘宝商品搜索](https://feedmcp.com/zh/apis/taobao/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜淘宝和天猫商品：标题、券后价、划线价、店铺、发货地、是不是天猫、是否包邮和主图，每页约 20 个，最多 50 页。价格多是推广渠道的券后价，常比商品页低；要页面价，拿 id 查淘宝商品详情 | $0.0209 |
| [淘宝商品详情](https://feedmcp.com/zh/apis/taobao/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个淘宝或天猫商品的标题、页面价、各规格的价格和库存、主图和详情图、店铺名，页面上有时还有原价、券后价、销量、品牌、参数和发货地 | $0.007 |

## [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [1688 商品搜索](https://feedmcp.com/zh/apis/alibaba1688/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜 1688 的批发货源：标题、起批价、起订量、销量、复购率、供应商和主图，可按价格区间和城市筛选，每页 20 个，可往后翻页 | $0.01 |
| [1688 商品详情](https://feedmcp.com/zh/apis/alibaba1688/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 1688 商品的标题、价格区间、起订量、库存、销量、各规格的价格和库存、商品参数、图片、发货地、运费和供应商 | $0.01 |
| [1688 商品评价](https://feedmcp.com/zh/apis/alibaba1688/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 1688 商品的买家评价：内容、星级、时间、买的规格和件数、晒图，可只看好评、中评、差评、有图或有文字的，每页最多 20 条 | $0.025 |
| [1688 以图搜货](https://feedmcp.com/zh/apis/alibaba1688/products/image/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 传一张商品图片的链接，在 1688 找最像的 5 个货源：标题、价格、起订量、成交数、供应商和主图 | $0.025 |
| [1688 店铺资料](https://feedmcp.com/zh/apis/alibaba1688/shops/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一家 1688 店铺的名称、服务评分、粉丝数、开店年数、实力商家和超级工厂标识、买家印象标签和基本信息，传店里任意一个商品的链接也能查 | $0.006 |
| [1688 店铺的商品](https://feedmcp.com/zh/apis/alibaba1688/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一家 1688 店铺在卖的商品：标题、价格、原价、起订量、销量、上架时间和主图，可按销量、价格或上新排序，每页 40 个，最多 10 页 | $0.025 |
| [1688 工厂搜索](https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按产品词找 1688 的源头工厂：店名、所在地、主营产品、厂房面积、员工人数、开店年数、回头率、响应率、履约率、验厂和认证、榜单名次，以及几个代表商品，每页约 20 家，可往后翻页 | $0.025 |
| [1688 工厂的商品](https://feedmcp.com/zh/apis/alibaba1688/factories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一家 1688 工厂在卖的商品：标题、价格、按数量的阶梯价、起订量、近一年销量、上架时间、特点标签和主图，每页 20 个，最多 10 页 | $0.0079 |
| [1688 工厂档案](https://feedmcp.com/zh/apis/alibaba1688/factories/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一家 1688 工厂的地址、成立时间、员工人数、厂房面积、产线和设备、年交易额、加工方式、起订量、认证和验厂、回头率、响应率、履约率、榜单名次和工商登记 | $0.006 |

## [拼多多](https://feedmcp.com/zh/apis/pinduoduo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [拼多多商品搜索](https://feedmcp.com/zh/apis/pinduoduo/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜拼多多商品：标题、拼团价、券后到手价、销量、库存、店铺、标签和主图，可按销量或价格排序，每页 20 个，最多 10 页 | $0.025 |
| [拼多多百亿补贴查询](https://feedmcp.com/zh/apis/pinduoduo/products/subsidy/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一批拼多多商品现在在不在百亿补贴里，一次最多 50 个，不管传几个都是一次的价。只回答在不在，不含标题和价格 | $0.0093 |
| [拼多多店铺的商品](https://feedmcp.com/zh/apis/pinduoduo/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一家拼多多店铺在卖的商品：标题、拼团价、原价和主图，每页最多 20 个，可往后翻页 | $0.025 |

## [闲鱼](https://feedmcp.com/zh/apis/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [闲鱼商品搜索](https://feedmcp.com/zh/apis/xianyu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜闲鱼的二手商品：标题、价格、所在地、想要人数、标签、发布时间、卖家昵称和主图，可按最新或价格排序、按价格区间筛选，每页 20 个，可往后翻页 | $0.025 |
| [闲鱼商品详情](https://feedmcp.com/zh/apis/xianyu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个闲鱼商品的标题、描述、价格、成色、是否已卖出、想要、浏览和收藏人数、所在地、运费、发布时间、图片、参数，以及卖家在售和已卖出的件数 | $0.025 |
| [闲鱼卖家在售商品](https://feedmcp.com/zh/apis/xianyu/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个闲鱼卖家正在卖的商品：标题、价格、想要人数、是否包邮、成色等标签和主图，还有在售总件数，每页 10 个，最多 20 页 | $0.003 |
| [闲鱼热搜词](https://feedmcp.com/zh/apis/xianyu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 闲鱼搜索页此刻的热搜词，约 10 个，带名次，可以直接拿去搜商品 | $0.003 |

## [得物](https://feedmcp.com/zh/apis/dewu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [得物商品搜索](https://feedmcp.com/zh/apis/dewu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词或货号搜得物国际站（POIZON）的商品：英文标题、货号、品牌、类目、发售日期、最低价、销量和主图，每页 20 个，可往后翻页。价格是韩元；中文、英文关键词都行 | $0.0159 |
| [得物各尺码价格](https://feedmcp.com/zh/apis/dewu/products/sizes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一件得物国际站（POIZON）商品每个尺码的价格和有没有货，还有最高价、货号、品牌、发售日期、参数和图片。价格是韩元；返回的 spu_id 可以拿去查国内得物的人民币价 | $0.003 |
| [得物商品价格](https://feedmcp.com/zh/apis/dewu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一件得物商品的最低价和最高价、官方发售价、货号、品牌、类目、全部尺码和图片，价格是国内得物的人民币价；不含各尺码的单独价格和库存 | $0.025 |

## [亚马逊](https://feedmcp.com/zh/apis/amazon/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [亚马逊商品搜索](https://feedmcp.com/zh/apis/amazon/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜亚马逊商品：标题、价格、原价、评分、评价数和主图，支持 11 个国家站，每页 10 个，可往后翻页 | $0.01 |
| [亚马逊商品详情](https://feedmcp.com/zh/apis/amazon/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个亚马逊商品的标题、品牌、价格、原价、评分、评价数、是否有货、类目、畅销榜排名、卖点、图片和卖家 | $0.006 |
| [亚马逊商品历史价格](https://feedmcp.com/zh/apis/amazon/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个亚马逊商品过去的价格走势：一天一行，分购物车价、亚马逊自营价、第三方新品最低价和 FBA 新品最低价，附有记录以来的最低价、最高价和出现日期，以及当前价格、评分和是否有货，最多能看 10 年 | $0.025 |
| [亚马逊各卖家报价](https://feedmcp.com/zh/apis/amazon/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个亚马逊美国站商品有哪些卖家在卖：每个卖家的价格、成色、发货方、配送说明、店铺评分和好评率，以及哪个是默认下单的卖家（Buy Box），一次约 10 条 | $0.025 |
| [亚马逊商品库存](https://feedmcp.com/zh/apis/amazon/products/stock/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个亚马逊美国站商品的默认卖家现在还剩多少件：能数清时给确切件数，卖家限购或不少于 999 件时给下限，还有每人限购几件。不含标题和价格 | $0.0087 |
| [亚马逊卖家的商品](https://feedmcp.com/zh/apis/amazon/sellers/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个亚马逊美国站卖家在卖的商品：标题、价格、划线价、评分、近一个月销量、促销标签和主图，每页约 16 个，可往后翻页 | $0.003 |
| [亚马逊商品评价](https://feedmcp.com/zh/apis/amazon/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个亚马逊商品页上展示的买家评价：标题、内容、星级、时间、有用数，以及是否已验证购买，通常十条左右 | $0.006 |
| [亚马逊畅销榜](https://feedmcp.com/zh/apis/amazon/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个类目的亚马逊畅销榜：名次、商品、价格、评分、评价数和主图，每页 20 个，可往后翻页 | $0.006 |
| [亚马逊类目商品](https://feedmcp.com/zh/apis/amazon/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个亚马逊美国站类目下的商品：标题、价格、评分、评价数、近一个月销量、是不是广告位、类目排名和主图，每页 24 个，可往后翻页 | $0.03 |

## [eBay](https://feedmcp.com/zh/apis/ebay/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [eBay 商品搜索](https://feedmcp.com/zh/apis/ebay/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜 eBay 在售商品：标题、价格、成色、运费、卖家和主图，支持 13 个国家站，可按成色和价格区间筛选，每页 20 个，可往后翻页 | $0.006 |
| [eBay 已成交商品](https://feedmcp.com/zh/apis/ebay/products/sold/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词查 eBay 最近卖出的商品：成交价、运费、成交日期、成色、卖家和主图，支持 13 个国家站，可设往前查多少天，每页 20 个，可往后翻页 | $0.006 |
| [eBay 商品详情](https://feedmcp.com/zh/apis/ebay/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 eBay 商品的标题、价格、成色、一口价还是拍卖、库存、已售数、品牌、类目、参数、图片、所在地、运费，以及卖家评价数和好评率 | $0.003 |

## [Etsy](https://feedmcp.com/zh/apis/etsy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Etsy 商品搜索](https://feedmcp.com/zh/apis/etsy/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜 Etsy 商品：标题、价格、原价、店铺 ID、店铺评分和评价数、主图，可按价格或最新排序，可换币种，每页 20 个，可往后翻页 | $0.006 |
| [Etsy 商品详情](https://feedmcp.com/zh/apis/etsy/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 Etsy 商品的标题、描述、价格、原价、库存、评分、评价数、规格选项、标签、图片、类目、发货国家和店铺 | $0.006 |
| [Etsy 店铺商品](https://feedmcp.com/zh/apis/etsy/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一家 Etsy 店铺在卖的商品：标题、价格、划线价、主图，以及店铺评分和评价数，可按最新或价格排序，每页最多 48 个 | $0.003 |

## [Temu](https://feedmcp.com/zh/apis/temu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Temu 商品搜索](https://feedmcp.com/zh/apis/temu/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜 Temu 美国站商品：标题、价格、原价、评分、评价数、销量、店铺 ID 和主图，可按销量、最新或价格排序，一次约 20 个，没有下一页 | $0.006 |
| [Temu 商品详情](https://feedmcp.com/zh/apis/temu/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 Temu 商品的标题、价格、原价、评分、评价数、销量、类目、各规格的价格和库存、参数、图片、视频，以及店铺评分、粉丝数和总销量 | $0.01 |

## [Shopee](https://feedmcp.com/zh/apis/shopee/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Shopee 商品搜索](https://feedmcp.com/zh/apis/shopee/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜 Shopee 商品：标题、价格、主图和发货地，支持新加坡、马来西亚、泰国、菲律宾、越南、印尼、台湾和巴西 8 个站，可按价格区间筛选和排序，一次给前 20 个。销量和评分多数站没有，巴西站有 | $0.0099 |
| [Shopee 商品资料和规格](https://feedmcp.com/zh/apis/shopee/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 Shopee 商品的标题、描述、品牌、类目、每个规格有没有货、参数、图片、视频和店铺资料（评分、粉丝数、商品数），支持 9 个国家站。不含价格和销量，要价格请用商品搜索 | $0.003 |
| [Shopee 商品评价](https://feedmcp.com/zh/apis/shopee/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 Shopee 商品的买家评价：星级、内容、日期、买的规格、图片、视频和卖家回复，每页约 20 条，可往后翻页。默认从五星往一星给，看差评请用 rating；不少买家只打星、没写字 | $0.0203 |

## [速卖通](https://feedmcp.com/zh/apis/aliexpress/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [速卖通商品搜索](https://feedmcp.com/zh/apis/aliexpress/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜速卖通商品：标题、价格、原价、评分、销量和图片，可按销量或价格排序，一次约 20 个，没有下一页 | $0.006 |
| [速卖通商品详情](https://feedmcp.com/zh/apis/aliexpress/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个速卖通商品的标题、描述、价格、原价、评分、评价数、销量、各规格的价格和库存、运费和发货地、参数、图片、视频和店铺，可选送到哪个国家、用哪种币 | $0.006 |
| [速卖通商品评价](https://feedmcp.com/zh/apis/aliexpress/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个速卖通商品的买家评价：英文译文和原文、星级、日期、买的规格、买家国家、图片、有用数和追评，每页 20 条，可往后翻页 | $0.006 |

## [沃尔玛](https://feedmcp.com/zh/apis/walmart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [沃尔玛商品搜索](https://feedmcp.com/zh/apis/walmart/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜沃尔玛美国站商品：标题、价格、原价、评分、评价数、是否有货、卖家、类目和主图，每页 20–40 个 | $0.006 |
| [沃尔玛商品详情](https://feedmcp.com/zh/apis/walmart/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个沃尔玛美国站商品的标题、价格、原价、品牌、评分、评价数、是否有货、描述和全部图片 | $0.003 |
| [沃尔玛类目商品](https://feedmcp.com/zh/apis/walmart/categories/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个沃尔玛美国站类目下的商品：标题、价格、原价、评分、评价数、是否有货、卖家和主图，可按销量、评分、新品或价格排序，每页约 40 个，最多 25 页 | $0.003 |
| [沃尔玛商品评价](https://feedmcp.com/zh/apis/walmart/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个沃尔玛商品的买家评价：标题、内容、星级、日期、有用数，以及是否已验证购买，一次最多 40 条，没有下一页 | $0.006 |

## [阿里国际站](https://feedmcp.com/zh/apis/alibaba/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [阿里国际站商品搜索](https://feedmcp.com/zh/apis/alibaba/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按英文关键词搜阿里国际站的批发商品：标题、价格区间、阶梯价、起订量、销量、认证，以及供应商的国家、年限和评分，可按销量排序、按价格和供应商国家筛选，每页 48 个，最多 10 页 | $0.006 |
| [阿里国际站商品详情](https://feedmcp.com/zh/apis/alibaba/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个阿里国际站商品的标题、描述、价格区间、阶梯价、起订量、销量、规格、参数、认证、图片、视频和发货国家，以及供应商的年限、评分、评价数和准时交货率 | $0.003 |

## [Google 购物](https://feedmcp.com/zh/apis/google_shopping/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Google 购物搜索](https://feedmcp.com/zh/apis/google_shopping/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 按关键词搜 Google 购物，一次比较多个商家的价格：标题、价格、划线价、商家、评分、评价数、配送说明、优惠标签和主图，支持 42 个国家和地区，可按价格区间筛选，每页 20–40 个 | $0.003 |
| [Google 购物各店报价](https://feedmcp.com/zh/apis/google_shopping/products/offers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 同一个商品在 Google 购物上有哪些商家在卖：每家的价格、是否有货、是不是二手、运费、退货说明和商家链接，第一页约 13 家，之后每页约 10 家，支持 42 个国家和地区 | $0.003 |
| [Google 购物商品评价](https://feedmcp.com/zh/apis/google_shopping/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 Google 购物商品的买家评价，Google 把各家网站的评价合在一起：标题、内容、星级、大概日期、评价者和来自哪个网站，可按星级筛选、按最新排序，每页 20 条 | $0.003 |
| [Google 购物历史价格](https://feedmcp.com/zh/apis/google_shopping/products/price_history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个 Google 购物商品近一年在各家店的价格走势：每家店的最新价、最低价、最高价和出现日期，以及每次变价的日期和价格，一般 3–5 家店，支持 42 个国家和地区 | $0.003 |

## [Shopify](https://feedmcp.com/zh/apis/shopify/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Shopify 店铺商品](https://feedmcp.com/zh/apis/shopify/shops/products/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一家 Shopify 店铺（独立站）的全部商品，新上架的在前：标题、价格、划线价、每个规格的价格、SKU 和是否有货、品牌、类型、标签、描述、图片和上架时间，每页最多 100 个 | $0.003 |

## [Google 搜索](https://feedmcp.com/zh/apis/google_search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Google 搜索结果](https://feedmcp.com/zh/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个关键词在 Google 上的自然搜索结果：排第几、标题、网址、摘要、网站名和日期，可选国家、语言、手机或电脑、最近多久，一次取 10 到 30 个，可往后翻到第 100 名，用来查排名、盯竞品 | $0.003 |
| [Google 相关问题和相关搜索](https://feedmcp.com/zh/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 搜一个词时，Google 结果页上的「大家还问」问题和底部的相关搜索，可选国家、语言和设备，用来写常见问题、找选题和长尾词 | $0.003 |
| [Google 关键词搜索量（批量）](https://feedmcp.com/zh/apis/google_search/keywords/volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一次查最多 1,000 个关键词在美国 Google 上的月搜索量，以及最近 12 个月每月的搜索量。一次一个价，词越多越划算；100 个以内用 seo.keywords.metrics.list 更便宜，还有难度和出价 | $0.2511 |

## [Google 趋势](https://feedmcp.com/zh/apis/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Google 趋势走势](https://feedmcp.com/zh/apis/google_trends/keywords/history/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个词的搜索热度怎么变：0–100 的走势，最近一小时到 2004 年至今都能看，可选国家，用来看淡旺季、判断一个词是在涨还是在跌 | $0.0062 |
| [Google 趋势对比](https://feedmcp.com/zh/apis/google_trends/keywords/compare/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 2 到 5 个词放在同一把尺子上比搜索热度：每个词一条走势，最高的那一刻是 100，最近一小时到 2004 年至今都能看，可选国家 | $0.0062 |
| [Google 搜索联想词](https://feedmcp.com/zh/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 在 Google 搜索框里输入一个词时，下拉框里联想出来的词，最多 10 个，可选网页、图片、新闻、YouTube 和购物，以及国家和语言，用来找长尾关键词 | $0.003 |
| [Google 热搜榜](https://feedmcp.com/zh/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个国家或地区现在在 Google 上突然热起来的 10 个搜索词：大概搜索量、什么时候开始热、相关新闻的标题和链接，支持 52 个国家和地区 | $0.003 |
| [Google 趋势分地区热度](https://feedmcp.com/zh/apis/google_trends/keywords/regions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个词在哪些国家搜得最多，选了国家就看各个州或省；一次最多 5 个词，可以比较每个地方更常搜哪一个。时间从最近一天到五年 | $0.003 |
| [Google 趋势相关词](https://feedmcp.com/zh/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 搜一个词的人还搜什么：最常搜的最多 25 个，带相对热度；涨得最快的最多 25 个，带涨幅。可选国家、时间和搜索类型，用来找新词和选题 | $0.003 |

## [Similarweb](https://feedmcp.com/zh/apis/similarweb/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Similarweb 网站流量](https://feedmcp.com/zh/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个网站的流量估算：月访问量、跳出率、每次看几页、平均停留多久、全球和国家排名、前 5 个国家占比、前三大流量来源、社交来源、带来流量的搜索词、同类网站和公司信息 | $0.006 |
| [Similarweb 同类网站](https://feedmcp.com/zh/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 和一个网站最像的网站，最多 20 个：域名、相似度、月访问量、类目、在主要国家的排名和网站介绍，用来找竞品 | $0.003 |
| [Similarweb 网站受众](https://feedmcp.com/zh/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个网站的访问者是谁：男女比例、年龄分布、还常看哪些类目、话题和网站，以及自然搜索和付费搜索各占多少 | $0.006 |

## [Ahrefs](https://feedmcp.com/zh/apis/ahrefs/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Ahrefs 网站概况](https://feedmcp.com/zh/apis/ahrefs/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个网站的 Ahrefs 数据：域名评分 DR、每月自然流量、这些流量值多少广告费、外链数和有多少个网站链接过来 | $0.0116 |
| [Ahrefs 外链](https://feedmcp.com/zh/apis/ahrefs/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 链接到一个网站的前 20 条外链：来源网页和标题、指向哪个网页、链接文字，以及来源网站的 DR | $0.0233 |
| [Ahrefs 关键词难度](https://feedmcp.com/zh/apis/ahrefs/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个关键词在 Ahrefs 上的难度 KD（0–100）、月搜索量、每次点击的广告价，以及排到前 10 大约要多少个网站链接过来 | $0.0124 |
| [Ahrefs 关键词建议](https://feedmcp.com/zh/apis/ahrefs/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 从一个词出发，拿到 Ahrefs 给的最多 20 个相关词和 20 个问句，每个带搜索量区间和难度档 | $0.0086 |

## [Semrush](https://feedmcp.com/zh/apis/semrush/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [Semrush 网站概况](https://feedmcp.com/zh/apis/semrush/domains/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个网站的 Semrush 数据：权威分、每月自然流量和排名词数、流量值多少广告费、付费流量、外链、有多少个网站链接过来、在 AI 回答里的可见度，以及带来最多流量的 10 个词，可选国家 | $0.0124 |
| [Semrush 关键词数据](https://feedmcp.com/zh/apis/semrush/keywords/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个关键词在 Semrush 上的月搜索量、难度、每次点击的广告价、广告竞争度和搜索意图，再给最多 30 个相关词和 30 个问句，每个都带搜索量和难度，可选国家 | $0.0124 |

## [SEO 关键词和外链](https://feedmcp.com/zh/apis/seo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [网站排名的关键词](https://feedmcp.com/zh/apis/seo/domains/keywords/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个网站在 Google 上有排名的关键词，带来流量最多的在前：排第几、排名的网页、大约带来多少流量、搜索量、难度、每次点击的广告价和搜索意图，可选国家，每页 100 个，可往后翻页 | $0.1008 |
| [网站流量最多的网页](https://feedmcp.com/zh/apis/seo/domains/pages/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一个网站里哪些网页从 Google 拿到流量：排名词最多的 100 个网页，每个带每月大约的流量、值多少广告费、有多少个词排在前 3 和前 10，以及排名新增、上升、下降的词数，可选国家 | $0.0698 |
| [网站的搜索竞争对手](https://feedmcp.com/zh/apis/seo/domains/competitors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 和一个网站在 Google 上抢同一批关键词的网站，最多 50 个：共同的关键词数、平均排名、一共有多少个排名词、每月大约的流量和值多少广告费，可选国家 | $0.0465 |
| [和竞品的关键词差距](https://feedmcp.com/zh/apis/seo/domains/keyword_gap/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 拿你的网站和一个竞品比：竞品有排名而你没有的词，或者两边都有排名的词，最多 100 个，给竞品带来流量最多的在前，每个带搜索量、难度、每次点击的广告价、搜索意图和两边各排第几 | $0.0543 |
| [外链明细](https://feedmcp.com/zh/apis/seo/domains/backlinks/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 谁链接到一个网站或一个网页：最多 100 个来源网站，每个列一条链接，带来源网页、链接文字、是不是 dofollow、第一次和最近一次发现的时间、来源网站有多强和垃圾分 | $0.0775 |
| [链接过来的网站](https://feedmcp.com/zh/apis/seo/domains/referring_domains/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 有哪些网站链接到一个网站：最强的 100 个，每个带链接数、有多少个网页链接过来、多少是 nofollow、垃圾分和第一次发现的时间 | $0.062 |
| [外链锚文本](https://feedmcp.com/zh/apis/seo/domains/anchors/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 别人链接到一个网站时用的是什么文字：最多 100 种，每种带链接数、有多少个网站在用、多少是 nofollow、垃圾分和第一次发现的时间 | $0.062 |
| [关键词搜索量和难度（批量）](https://feedmcp.com/zh/apis/seo/keywords/metrics/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 一次查最多 100 个关键词：月搜索量、难度（0–100）、每次点击的广告价、广告竞争度、出价区间、搜索意图和最近 12 个月每月的搜索量，可选国家。查一个词和查 100 个词一个价 | $0.0698 |
| [长尾关键词](https://feedmcp.com/zh/apis/seo/keywords/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 从一个词出发，拿到最多 100 个包含它的搜索词，搜得最多的在前，每个带月搜索量、难度、每次点击的广告价、搜索意图和最近 12 个月的搜索量，可选国家 | $0.0698 |
| [AI 提问量](https://feedmcp.com/zh/apis/seo/keywords/ai_volume/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 美国用户每月大约有多少次向 AI 助手问到这些关键词，一次最多 100 个，带最近 12 个月每月的数字，用来挑 GEO 要做的词。数字是估算 | $0.0558 |

## [网页检测](https://feedmcp.com/zh/apis/web/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [网页 SEO 体检](https://feedmcp.com/zh/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 检查一个网页的 SEO：能不能被收录、标题和描述、标准网址、h1、图片替代文字、内外链数量、结构化数据、分享卡片、多语言标记，以及 robots.txt 有没有拦住 Google 和 ChatGPT、Claude、Perplexity 的爬虫，并按轻重列出问题 | $0.003 |
| [网页测速](https://feedmcp.com/zh/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 用 Google Lighthouse 现场测一个网页：性能、无障碍、最佳做法和 SEO 四项得分，LCP、CLS、TBT 等加载用时，网页多大，以及没通过的检查项。可选手机或电脑，一般一分钟多 | $0.0155 |

## [AI 回答（GEO）](https://feedmcp.com/zh/apis/ai_answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [ChatGPT 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/chatgpt/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 问 ChatGPT 一个问题，拿到完整回答，以及引用的网页和回答里的链接。用来看你的品牌有没有被提到、AI 参考了哪些网站 | $0.006 |
| [Google AI 概览的回答和来源](https://feedmcp.com/zh/apis/ai_answers/google_ai_overview/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 问 Google AI 概览一个问题，拿到完整回答，以及引用的来源；这个词没有出现 AI 概览时会直接告诉你，不收费。用来看你的品牌有没有被提到、AI 参考了哪些网站 | $0.006 |
| [Google AI 模式的回答和来源](https://feedmcp.com/zh/apis/ai_answers/google_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 问 Google AI 模式一个问题，拿到完整回答，以及引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站 | $0.006 |
| [Gemini 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/gemini/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 问 Gemini 一个问题，拿到完整回答，以及引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站 | $0.006 |
| [Perplexity 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/perplexity/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 问 Perplexity 一个问题，拿到完整回答，以及引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站 | $0.006 |
| [Copilot 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/copilot/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 问 Copilot 一个问题，拿到完整回答，以及引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站 | $0.006 |
| [Bing AI 模式的回答和来源](https://feedmcp.com/zh/apis/ai_answers/bing_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 问 Bing AI 模式一个问题，拿到完整回答，以及引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站 | $0.003 |
| [Claude 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/claude/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 问 Claude 一个问题，拿到完整回答，以及它上网搜索时引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站。问的是网页版 | $0.0145 |
| [Grok 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/grok/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 问 Grok 一个问题，拿到完整回答，以及参考的网页和它搜过的词。用来看你的品牌有没有被提到、AI 参考了哪些网站。问的是网页版 | $0.0081 |
| [Meta AI 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/meta_ai/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 问 Meta AI 一个问题，拿到完整回答，以及引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站。就是 Facebook、Instagram 里的那个 AI，问的是网页版 | $0.007 |
| [豆包的回答和来源](https://feedmcp.com/zh/apis/ai_answers/doubao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 问豆包一个问题，拿到完整回答，以及参考的网页和它搜过的词。用来看你的品牌有没有被提到、AI 参考了哪些网站。问的是网页版，不登录 | $0.0116 |
| [DeepSeek 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/deepseek/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 问 DeepSeek 一个问题，拿到完整回答，以及引用的网页。用来看你的品牌有没有被提到、AI 参考了哪些网站。问的是网页版，不是官方 API | $0.0355 |
| [元宝的回答和来源](https://feedmcp.com/zh/apis/ai_answers/yuanbao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 问元宝一个问题，拿到完整回答，以及引用的网页和回答里展示的视频。用来看你的品牌有没有被提到、AI 参考了哪些网站。问的是网页版 | $0.0355 |
| [千问的回答和来源](https://feedmcp.com/zh/apis/ai_answers/qwen/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 问千问一个问题，拿到完整回答，以及参考的网页和它搜过的词。用来看你的品牌有没有被提到、AI 参考了哪些网站。问的是网页版 | $0.0116 |

---

网页版: https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site

---

> 在线文档：[https://feedmcp.com/zh/apis/](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
