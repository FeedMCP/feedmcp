# FeedMCP 全量 API 接口速查表（21 个平台 · 194 个端点）| Complete API Reference

> **一把 Key、一套统一 JSON Schema**：覆盖抖音（含星图与巨量算数）、小红书（含蒲公英）、B站（哔哩哔哩）、微信公众号、微信视频号、微信搜一搜/微信指数、微博、知乎、快手及 TikTok、YouTube、Instagram、X、Reddit、Telegram、LinkedIn、四大广告库等 **21 个平台、194 个公开只读接口**。按次付费 **$0.003 起**，无月费、余额永不过期、**失败与 404 扣费 $0.00**；新用户邮箱注册送 **$0.10 试用额度**（免绑卡）。

- **中文在线调试文档（Apifox）**：[https://feedmcp.apifox.cn](https://feedmcp.apifox.cn)（镜像：[s.apifox.cn/apidoc/docs-site/5528840](https://s.apifox.cn/apidoc/docs-site/5528840/)）
- **Python SDK（零依赖）**：`pip install feedmcp-sdk`（[PyPI](https://pypi.org/project/feedmcp-sdk/) · [源码](../packages/python)）
- **JS / TS SDK（零依赖）**：`npm install feedmcp`（[npm](https://www.npmjs.com/package/feedmcp) · [源码](../packages/js)）
- **远程 MCP 服务**：`https://api.feedmcp.com/mcp`（支持 **ChatGPT / Claude OAuth 2.1 免 Key 授权登录**，也支持 Claude Code / Cursor / Codex / Cherry Studio）
- **21 平台实时可用率状态页**：[https://feedmcp.com/zh/status/](https://feedmcp.com/zh/status/?utm_source=github)
- **完整价格表与机器可读目录**：[pricing](https://feedmcp.com/zh/pricing/?utm_source=github) · [prices.json](https://feedmcp.com/prices.json) · [openapi.json](https://feedmcp.com/openapi.json)

目录版本：`207c855a0b600595` · Base URL：`https://api.feedmcp.com` · 鉴权：`Authorization: Bearer fmk_live_...`

## 快速调用示例（Python SDK）

```python
from feedmcp import FeedMCPClient

client = FeedMCPClient()  # 自动读取环境变量 FEEDMCP_API_KEY

# 1) 跨平台品牌关键词搜索（一次查国内 8 个平台，失败平台不收费）
multi = client.search_posts("瑞幸咖啡", "cn")

# 2) 单平台调用（任意 194 个接口，支持 max_price 预算上限）
res = client.call("douyin.videos.search", {"keyword": "露营", "sort": "likes"}, max_price="0.03")
for item in res["data"]["items"]:
    print(item["id"], item["text"][:40], item["metrics"])
```

## 21 个平台目录导航

| 平台 | 平台 ID | 接口数 | 官网平台页 |
|---|---|---|---|
| 抖音 (Douyin) | `douyin` | 29 | [feedmcp.com/zh/apis/douyin/](https://feedmcp.com/zh/apis/douyin/?utm_source=github) |
| 小红书 (Xiaohongshu / RedNote) | `xiaohongshu` | 22 | [feedmcp.com/zh/apis/xiaohongshu/](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github) |
| B站 / 哔哩哔哩 (Bilibili) | `bilibili` | 8 | [feedmcp.com/zh/apis/bilibili/](https://feedmcp.com/zh/apis/bilibili/?utm_source=github) |
| 微信公众号 (WeChat MP) | `wechat_mp` | 8 | [feedmcp.com/zh/apis/wechat_mp/](https://feedmcp.com/zh/apis/wechat_mp/?utm_source=github) |
| 微信视频号 (WeChat Channels) | `wechat_channels` | 7 | [feedmcp.com/zh/apis/wechat_channels/](https://feedmcp.com/zh/apis/wechat_channels/?utm_source=github) |
| 微信搜一搜与微信指数 (WeChat Search & Index) | `wechat` | 3 | [feedmcp.com/zh/apis/wechat/](https://feedmcp.com/zh/apis/wechat/?utm_source=github) |
| 微博 (Weibo) | `weibo` | 8 | [feedmcp.com/zh/apis/weibo/](https://feedmcp.com/zh/apis/weibo/?utm_source=github) |
| 知乎 (Zhihu) | `zhihu` | 10 | [feedmcp.com/zh/apis/zhihu/](https://feedmcp.com/zh/apis/zhihu/?utm_source=github) |
| 快手 (Kuaishou) | `kuaishou` | 8 | [feedmcp.com/zh/apis/kuaishou/](https://feedmcp.com/zh/apis/kuaishou/?utm_source=github) |
| TikTok | `tiktok` | 15 | [feedmcp.com/zh/apis/tiktok/](https://feedmcp.com/zh/apis/tiktok/?utm_source=github) |
| YouTube | `youtube` | 8 | [feedmcp.com/zh/apis/youtube/](https://feedmcp.com/zh/apis/youtube/?utm_source=github) |
| Instagram | `instagram` | 9 | [feedmcp.com/zh/apis/instagram/](https://feedmcp.com/zh/apis/instagram/?utm_source=github) |
| X / Twitter | `x` | 21 | [feedmcp.com/zh/apis/x/](https://feedmcp.com/zh/apis/x/?utm_source=github) |
| Threads | `threads` | 5 | [feedmcp.com/zh/apis/threads/](https://feedmcp.com/zh/apis/threads/?utm_source=github) |
| Telegram | `telegram` | 3 | [feedmcp.com/zh/apis/telegram/](https://feedmcp.com/zh/apis/telegram/?utm_source=github) |
| Reddit | `reddit` | 6 | [feedmcp.com/zh/apis/reddit/](https://feedmcp.com/zh/apis/reddit/?utm_source=github) |
| LinkedIn | `linkedin` | 8 | [feedmcp.com/zh/apis/linkedin/](https://feedmcp.com/zh/apis/linkedin/?utm_source=github) |
| Facebook | `facebook` | 5 | [feedmcp.com/zh/apis/facebook/](https://feedmcp.com/zh/apis/facebook/?utm_source=github) |
| Pinterest | `pinterest` | 3 | [feedmcp.com/zh/apis/pinterest/](https://feedmcp.com/zh/apis/pinterest/?utm_source=github) |
| Meta 广告库 (Meta Ad Library) | `meta` | 5 | [feedmcp.com/zh/apis/meta/](https://feedmcp.com/zh/apis/meta/?utm_source=github) |
| Google 广告透明中心 (Google Ads Transparency) | `google` | 3 | [feedmcp.com/zh/apis/google/](https://feedmcp.com/zh/apis/google/?utm_source=github) |

## 抖音 (Douyin)（29 个接口）

ID 获取说明：作品 ID 是视频链接 /video/ 后面的数字；账号用主页链接 /user/ 后面的 sec_user_id，不是抖音号。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/douyin/](https://feedmcp.com/zh/apis/douyin/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `douyin.videos.get` | `GET /v1/douyin/videos/get` | **抖音作品详情**：一个作品的文案、话题、封面、时长、作者，以及播放、点赞、评论、分享、收藏数 | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/videos/get/?utm_source=github) |
| `douyin.videos.comments.list` | `GET /v1/douyin/videos/comments/list` | **抖音作品评论**：一个作品下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github) |
| `douyin.users.get` | `GET /v1/douyin/users/get` | **抖音账号资料**：账号的昵称、抖音号、简介、头像、认证，以及粉丝、关注、作品、获赞数 | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github) |
| `douyin.users.videos.list` | `GET /v1/douyin/users/videos/list` | **抖音账号的作品**：一个账号发过的作品，从新到旧，可翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github) |
| `douyin.trends.list` | `GET /v1/douyin/trends/list` | **抖音热榜**：抖音热榜此刻的热点词：排名、热度和标签 | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github) |
| `douyin.videos.search` | `GET /v1/douyin/videos/search` | **抖音视频搜索**：按关键词搜视频，可按综合、最多点赞、最新发布排序，可限定发布时间 | $0.03 | [文档](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github) |
| `douyin.videos.comments.replies.list` | `GET /v1/douyin/videos/comments/replies/list` | **抖音评论的回复**：一条抖音评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/videos/comments/replies/list/?utm_source=github) |
| `douyin.users.search` | `GET /v1/douyin/users/search` | **抖音账号搜索**：按关键词找抖音账号：sec_user_id、昵称、头像，以及粉丝、获赞和作品数，每页 30 个 | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github) |
| `douyin.xingtu.creators.lookup` | `GET /v1/douyin/xingtu/creators/lookup` | **抖音账号换星图 ID**：用抖音账号的 sec_user_id（或主页链接）查它在星图上的达人 ID，星图类接口都要这个 ID | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/?utm_source=github) |
| `douyin.xingtu.creators.search` | `GET /v1/douyin/xingtu/creators/search` | **星图达人搜索**：在星图达人广场按昵称或内容找达人：粉丝数、报价、预期播放、互动率、完播率、CPM 和星图指数，每页 20 个，可按粉丝数筛选 | $0.006 | [文档](https://feedmcp.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github) |
| `douyin.xingtu.creators.get` | `GET /v1/douyin/xingtu/creators/get` | **星图达人资料**：一个星图达人的昵称、头像、性别、地区、粉丝数、内容标签，以及对应的抖音账号 | $0.006 | [文档](https://feedmcp.com/zh/apis/douyin/xingtu/creators/get/?utm_source=github) |
| `douyin.xingtu.creators.rates.get` | `GET /v1/douyin/xingtu/creators/rates/get` | **星图达人报价**：一个达人在星图上每种合作的报价：植入视频、定制视频、短剧、共创等，含原价和结算方式（人民币） | $0.06 | [文档](https://feedmcp.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github) |
| `douyin.xingtu.creators.followers.get` | `GET /v1/douyin/xingtu/creators/followers/get` | **星图达人粉丝画像**：一个达人粉丝的分布：性别、年龄、省份、城市、城市等级、设备品牌、兴趣和八大人群，每项带人数和占比 | $0.006 | [文档](https://feedmcp.com/zh/apis/douyin/xingtu/creators/followers/get/?utm_source=github) |
| `douyin.xingtu.creators.audience.get` | `GET /v1/douyin/xingtu/creators/audience/get` | **星图达人观众画像**：看过这个达人作品的观众分布：性别、年龄、地域、城市等级、设备、兴趣和八大人群 | $0.006 | [文档](https://feedmcp.com/zh/apis/douyin/xingtu/creators/audience/get/?utm_source=github) |
| `douyin.xingtu.creators.metrics` | `GET /v1/douyin/xingtu/creators/metrics` | **星图达人传播数据**：一个达人近期作品的播放中位数、平均点赞评论分享、互动率、完播率、平均观看时长，以及预估 CPM 和 CPE | $0.006 | [文档](https://feedmcp.com/zh/apis/douyin/xingtu/creators/metrics/?utm_source=github) |
| `douyin.xingtu.creators.costs.get` | `GET /v1/douyin/xingtu/creators/costs/get` | **星图达人性价比**：星图对一个达人的预估播放量和预估 CPM、CPE（21-60 秒和 60 秒以上视频，人民币） | $0.01 | [文档](https://feedmcp.com/zh/apis/douyin/xingtu/creators/costs/get/?utm_source=github) |
| `douyin.xingtu.creators.content_mix.get` | `GET /v1/douyin/xingtu/creators/content_mix/get` | **星图达人内容分布**：一个达人近期作品都是什么内容：每个内容类型的作品数和占比 | $0.006 | [文档](https://feedmcp.com/zh/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github) |
| `douyin.xingtu.creators.videos.list` | `GET /v1/douyin/xingtu/creators/videos/list` | **星图达人的作品**：一个达人的作品，带星图给的播放量、点赞、评论、完播率和互动率，每页 20 条 | $0.006 | [文档](https://feedmcp.com/zh/apis/douyin/xingtu/creators/videos/list/?utm_source=github) |
| `douyin.xingtu.creators.similar.list` | `GET /v1/douyin/xingtu/creators/similar/list` | **星图相似达人**：星图推荐的和这个达人内容相近的达人：粉丝数、预期播放、星图指数和 CPM | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/xingtu/creators/similar/list/?utm_source=github) |
| `douyin.xingtu.videos.report.get` | `GET /v1/douyin/xingtu/videos/report/get` | **星图视频数据报告**：星图对一条抖音视频的数据：播放量、点赞、评论、分享、收藏、完播率、互动率和时长 | $0.006 | [文档](https://feedmcp.com/zh/apis/douyin/xingtu/videos/report/get/?utm_source=github) |
| `douyin.index.keywords.history` | `GET /v1/douyin/index/keywords/history` | **巨量算数关键词指数**：1–5 个关键词在抖音每天的综合指数和搜索指数，默认最近 30 天，可限定省份 | $0.01 | [文档](https://feedmcp.com/zh/apis/douyin/index/keywords/history/?utm_source=github) |
| `douyin.index.keywords.related` | `GET /v1/douyin/index/keywords/related` | **巨量算数关联词**：和一个关键词关联最强的词（按周算）：关联度排名、搜索指数和关联度变化 | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/index/keywords/related/?utm_source=github) |
| `douyin.index.keywords.audience.get` | `GET /v1/douyin/index/keywords/audience/get` | **巨量算数关键词人群画像**：在抖音搜和看这个关键词的人：年龄、性别、省份、城市、城市等级和兴趣分布，每项带占比和 TGI | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/index/keywords/audience/get/?utm_source=github) |
| `douyin.index.trends.list` | `GET /v1/douyin/index/trends/list` | **巨量算数实时热点**：巨量算数的实时热点榜或上升最快的热点榜，约 30 条：热点、热度指数和分类 | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/index/trends/list/?utm_source=github) |
| `douyin.index.videos.search` | `GET /v1/douyin/index/videos/search` | **巨量算数高指数视频**：巨量算数为一个关键词推荐的高指数视频：文案、作者、点赞、指数、时长，可只看低粉爆款、高完播、高涨粉或高点赞的 | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/index/videos/search/?utm_source=github) |
| `douyin.index.creators.metrics` | `GET /v1/douyin/index/creators/metrics` | **巨量算数达人核心指标**：一个达人近 7 天和近 30 天平均每天的点赞、涨粉、分享和评论，以及环比变化 | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/index/creators/metrics/?utm_source=github) |
| `douyin.index.creators.audience.get` | `GET /v1/douyin/index/creators/audience/get` | **巨量算数达人粉丝画像**：一个达人粉丝的性别、年龄、省份、城市、城市等级、设备品牌、设备价格和兴趣，每项带占比和 TGI | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/index/creators/audience/get/?utm_source=github) |
| `douyin.index.creators.videos.list` | `GET /v1/douyin/index/creators/videos/list` | **巨量算数达人热门视频**：一个达人在一段时间（最多 30 天）里的热门视频，可按点赞、评论、分享、涨粉、指数或发布时间排，每类 12 条 | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/index/creators/videos/list/?utm_source=github) |
| `douyin.users.history` | `GET /v1/douyin/users/history` | **抖音账号每日数据**：一个抖音账号最近一段时间每天新增的点赞、作品、评论或分享数 | $0.003 | [文档](https://feedmcp.com/zh/apis/douyin/users/history/?utm_source=github) |

## 小红书 (Xiaohongshu / RedNote)（22 个接口）

ID 获取说明：笔记 ID 是笔记链接 /explore/ 后面那一串；也可以直接传分享链接（xhslink.com）。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/xiaohongshu/](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `xiaohongshu.notes.get` | `GET /v1/xiaohongshu/notes/get` | **小红书笔记详情**：一篇笔记的标题、正文、话题、封面、作者，以及点赞、收藏、评论、分享数 | $0.02（主线路失败、改走备用线路时 $0.03） | [文档](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github) |
| `xiaohongshu.notes.comments.list` | `GET /v1/xiaohongshu/notes/comments/list` | **小红书笔记评论**：一篇笔记下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.03 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github) |
| `xiaohongshu.users.get` | `GET /v1/xiaohongshu/users/get` | **小红书博主资料**：博主的昵称、小红书号、简介、头像，以及粉丝、关注、获赞与收藏数 | $0.03 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/users/get/?utm_source=github) |
| `xiaohongshu.users.notes.list` | `GET /v1/xiaohongshu/users/notes/list` | **小红书博主的笔记**：一个博主发过的笔记，从新到旧，可翻页 | $0.03 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github) |
| `xiaohongshu.notes.search` | `GET /v1/xiaohongshu/notes/search` | **小红书笔记搜索**：按关键词搜笔记，可按综合、最新、最多点赞排序，可限定发布时间 | $0.04 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github) |
| `xiaohongshu.notes.comments.replies.list` | `GET /v1/xiaohongshu/notes/comments/replies/list` | **小红书评论的回复**：一条小红书评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.03 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github) |
| `xiaohongshu.users.search` | `GET /v1/xiaohongshu/users/search` | **小红书账号搜索**：按关键词找小红书账号：用户 ID、小红书号、昵称、简介、头像、认证和粉丝数，每页 20 个 | $0.03 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/users/search/?utm_source=github) |
| `xiaohongshu.pgy.creators.search` | `GET /v1/xiaohongshu/pgy/creators/search` | **蒲公英博主搜索**：在蒲公英按笔记内容或昵称找博主：粉丝数、图文和视频报价、阅读和互动中位数、阅读成本、视频完播率、粉丝增长，每页 20 个 | $0.06 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github) |
| `xiaohongshu.pgy.creators.get` | `GET /v1/xiaohongshu/pgy/creators/get` | **蒲公英博主资料**：一个博主在蒲公英上的资料：昵称、小红书号、地区、标签、粉丝数、获赞与收藏、商业笔记数、图文和视频报价、签约机构 | $0.06 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/get/?utm_source=github) |
| `xiaohongshu.pgy.creators.metrics` | `GET /v1/xiaohongshu/pgy/creators/metrics` | **蒲公英博主数据概览**：蒲公英给一个博主的核心数据：曝光、阅读和互动中位数，图文和视频的预估 CPM、CPE、阅读成本，30 天粉丝增长率和回复率 | $0.06 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github) |
| `xiaohongshu.pgy.creators.performance` | `GET /v1/xiaohongshu/pgy/creators/performance` | **蒲公英博主笔记表现**：一个博主近 30 天笔记的表现：曝光、阅读、互动、点赞、收藏、评论、分享的中位数，互动率、视频完播率、图文 3 秒阅读率，以及百赞和千赞比例 | $0.06 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/performance/?utm_source=github) |
| `xiaohongshu.pgy.creators.costs.history` | `GET /v1/xiaohongshu/pgy/creators/costs/history` | **蒲公英博主每日数据**：一个博主最近 30 天每天的曝光、阅读、互动，以及 CPM、CPE、CPV | $0.06 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github) |
| `xiaohongshu.pgy.creators.followers.get` | `GET /v1/xiaohongshu/pgy/creators/followers/get` | **蒲公英博主粉丝画像**：一个博主粉丝的分布：性别、年龄、省份、城市、设备和兴趣，每项带占比 | $0.06 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github) |
| `xiaohongshu.pgy.creators.followers.metrics` | `GET /v1/xiaohongshu/pgy/creators/followers/metrics` | **蒲公英博主粉丝质量**：一个博主近 30 天的涨粉、活跃粉丝、互动粉丝、阅读粉丝和购买粉丝的人数和占比 | $0.06 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github) |
| `xiaohongshu.pgy.creators.followers.history` | `GET /v1/xiaohongshu/pgy/creators/followers/history` | **蒲公英博主粉丝趋势**：一个博主最近 30 天每天的粉丝数 | $0.06 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github) |
| `xiaohongshu.pgy.creators.notes.list` | `GET /v1/xiaohongshu/pgy/creators/notes/list` | **蒲公英博主笔记案例**：一个博主的 8 篇笔记（最新、阅读最多或互动最多），带蒲公英给的曝光、阅读、互动和收藏数，以及合作品牌 | $0.06 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github) |
| `xiaohongshu.pgy.creators.similar.list` | `GET /v1/xiaohongshu/pgy/creators/similar/list` | **蒲公英相似博主**：蒲公英推荐的和这个博主相似的博主：粉丝数和图文、视频报价，每页 4 个 | $0.06 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github) |
| `xiaohongshu.pgy.notes.get` | `GET /v1/xiaohongshu/pgy/notes/get` | **蒲公英笔记数据**：蒲公英给品牌看的一篇笔记的数据：标题、正文、曝光、阅读、点赞、收藏、评论、分享 | $0.06 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/get/?utm_source=github) |
| `xiaohongshu.pgy.notes.trending` | `GET /v1/xiaohongshu/pgy/notes/trending` | **蒲公英内容广场热门笔记**：蒲公英内容广场的热门笔记榜：小红书热门、产品种草、电商推广、蒲公英合作等 8 个榜，近 3–30 天，带阅读、点赞、收藏、评论数 | $0.06 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/trending/?utm_source=github) |
| `xiaohongshu.pgy.keywords.metrics` | `GET /v1/xiaohongshu/pgy/keywords/metrics` | **蒲公英关键词概览**：一个关键词在小红书近 30 天的搜索指数、笔记数、创作者数、曝光、阅读、互动，以及和上个周期比的变化 | $0.06 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github) |
| `xiaohongshu.pgy.keywords.history` | `GET /v1/xiaohongshu/pgy/keywords/history` | **蒲公英关键词每日指数**：一个关键词最近约 3 个月每天的搜索指数、笔记数、创作者数、曝光、阅读和互动 | $0.06 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/history/?utm_source=github) |
| `xiaohongshu.pgy.keywords.related` | `GET /v1/xiaohongshu/pgy/keywords/related` | **蒲公英关键词关联词**：用户搜这个词之前和之后还搜了什么：每个词的搜索指数，用来扩选题 | $0.06 | [文档](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/related/?utm_source=github) |

## B站 / 哔哩哔哩 (Bilibili)（8 个接口）

ID 获取说明：视频用 BV 号（BV 开头）；用户用 UID（空间链接 space.bilibili.com/ 后面的数字）。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/bilibili/](https://feedmcp.com/zh/apis/bilibili/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `bilibili.videos.get` | `GET /v1/bilibili/videos/get` | **B站视频详情**：一个视频的标题、简介、封面、时长、UP 主，以及播放、点赞、投币、收藏、弹幕、评论数 | $0.003 | [文档](https://feedmcp.com/zh/apis/bilibili/videos/get/?utm_source=github) |
| `bilibili.videos.comments.list` | `GET /v1/bilibili/videos/comments/list` | **B站视频评论**：一个视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github) |
| `bilibili.users.get` | `GET /v1/bilibili/users/get` | **B站 UP 主资料**：UP 主的昵称、签名、头像、认证和等级 | $0.003 | [文档](https://feedmcp.com/zh/apis/bilibili/users/get/?utm_source=github) |
| `bilibili.users.videos.list` | `GET /v1/bilibili/users/videos/list` | **B站 UP 主的视频**：一个 UP 主发过的视频，从新到旧，可翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/bilibili/users/videos/list/?utm_source=github) |
| `bilibili.videos.search` | `GET /v1/bilibili/videos/search` | **B站视频搜索**：按关键词搜视频，可按综合、最多播放、最新发布排序 | $0.003 | [文档](https://feedmcp.com/zh/apis/bilibili/videos/search/?utm_source=github) |
| `bilibili.trends.list` | `GET /v1/bilibili/trends/list` | **B站热搜**：B站此刻的热门搜索词 | $0.003 | [文档](https://feedmcp.com/zh/apis/bilibili/trends/list/?utm_source=github) |
| `bilibili.videos.comments.replies.list` | `GET /v1/bilibili/videos/comments/replies/list` | **B站评论的回复**：一条B站评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/bilibili/videos/comments/replies/list/?utm_source=github) |
| `bilibili.users.search` | `GET /v1/bilibili/users/search` | **B站账号搜索**：按关键词找B站账号：UID、昵称、头像和粉丝数，每页 20 个 | $0.003 | [文档](https://feedmcp.com/zh/apis/bilibili/users/search/?utm_source=github) |

## 微信公众号 (WeChat MP)（8 个接口）

ID 获取说明：文章用 mp.weixin.qq.com 的文章链接；公众号用 gh_ 开头的原始 ID 或微信号。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/wechat_mp/](https://feedmcp.com/zh/apis/wechat_mp/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `wechat_mp.articles.get` | `GET /v1/wechat_mp/articles/get` | **公众号文章全文**：一篇公众号文章的标题、公众号、作者、发布时间、封面、摘要和正文 | $0.03 | [文档](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github) |
| `wechat_mp.articles.stats` | `GET /v1/wechat_mp/articles/stats` | **公众号文章阅读数和互动**：一篇公众号文章的阅读数、点赞数、在看数、分享数、收藏数和评论数 | $0.03 | [文档](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github) |
| `wechat_mp.articles.comments.list` | `GET /v1/wechat_mp/articles/comments/list` | **公众号文章留言**：一篇公众号文章下的精选留言：内容、时间、留言者和点赞数 | $0.03 | [文档](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github) |
| `wechat_mp.accounts.get` | `GET /v1/wechat_mp/accounts/get` | **公众号资料**：公众号的名称、简介、头像和认证主体 | $0.03 | [文档](https://feedmcp.com/zh/apis/wechat_mp/accounts/get/?utm_source=github) |
| `wechat_mp.accounts.articles.list` | `GET /v1/wechat_mp/accounts/articles/list` | **公众号历史文章**：一个公众号发过的文章：标题、链接、封面、摘要、发布时间，从新到旧，可翻页 | $0.03 | [文档](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github) |
| `wechat_mp.articles.comments.replies.list` | `GET /v1/wechat_mp/articles/comments/replies/list` | **公众号留言的回复**：公众号文章里一条留言下面的回复（包括作者回复）：内容、时间和回复者 | $0.03 | [文档](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/replies/list/?utm_source=github) |
| `wechat_mp.articles.search` | `GET /v1/wechat_mp/articles/search` | **公众号文章搜索**：通过微信搜一搜按关键词搜公众号文章：标题、摘要、公众号、发布时间、封面和链接，可按最新、最热排序和限定发布时间，可往后翻页 | $0.03 | [文档](https://feedmcp.com/zh/apis/wechat_mp/articles/search/?utm_source=github) |
| `wechat_mp.accounts.owner.get` | `GET /v1/wechat_mp/accounts/owner/get` | **公众号主体信息**：一个公众号的注册主体：公司名、主体类型、注册国家、认证状态和日期、注册时间，以及授权的第三方服务 | $0.22 | [文档](https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/?utm_source=github) |

## 微信视频号 (WeChat Channels)（7 个接口）

ID 获取说明：账号用 v2_ 开头、@finder 结尾的视频号 ID；作品用纯数字的作品 ID（账号作品列表里的 id）。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/wechat_channels/](https://feedmcp.com/zh/apis/wechat_channels/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `wechat_channels.users.get` | `GET /v1/wechat_channels/users/get` | **视频号账号资料**：视频号的名字、简介、头像、地区、认证和作品数 | $0.03 | [文档](https://feedmcp.com/zh/apis/wechat_channels/users/get/?utm_source=github) |
| `wechat_channels.users.videos.list` | `GET /v1/wechat_channels/users/videos/list` | **视频号账号的作品**：一个视频号发过的作品，从新到旧，带点赞、收藏、转发和评论数，可翻页 | $0.03 | [文档](https://feedmcp.com/zh/apis/wechat_channels/users/videos/list/?utm_source=github) |
| `wechat_channels.videos.get` | `GET /v1/wechat_channels/videos/get` | **视频号作品详情**：一条作品的文案、封面、时长、作者，以及点赞、收藏、转发和评论数 | $0.03 | [文档](https://feedmcp.com/zh/apis/wechat_channels/videos/get/?utm_source=github) |
| `wechat_channels.videos.comments.list` | `GET /v1/wechat_channels/videos/comments/list` | **视频号作品评论**：一条作品下的评论：内容、时间、评论者、地区和点赞数，可翻页 | $0.03 | [文档](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github) |
| `wechat_channels.videos.search` | `GET /v1/wechat_channels/videos/search` | **视频号视频搜索**：通过微信搜一搜按关键词搜视频号视频：文案、作者、发布时间、时长、封面，可按最新、最热、发布时间和时长筛选，可往后翻页 | $0.03 | [文档](https://feedmcp.com/zh/apis/wechat_channels/videos/search/?utm_source=github) |
| `wechat_channels.videos.comments.replies.list` | `GET /v1/wechat_channels/videos/comments/replies/list` | **视频号评论的回复**：一条视频号评论下面的回复：内容、时间、回复者和点赞数，可往后翻页 | $0.025 | [文档](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/replies/list/?utm_source=github) |
| `wechat_channels.users.live_replays.list` | `GET /v1/wechat_channels/users/live_replays/list` | **视频号直播回放**：一个视频号的直播回放：标题、开播时间、时长、封面，以及点赞、评论、转发和收藏数，可往后翻页 | $0.09 | [文档](https://feedmcp.com/zh/apis/wechat_channels/users/live_replays/list/?utm_source=github) |

## 微信搜一搜与微信指数 (WeChat Search & Index)（3 个接口）

ID 获取说明：传关键词即可。搜到的公众号用 gh_ 开头的原始 ID，视频号用 v2_…@finder，小程序用 gh_ 开头的原始 ID。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/wechat/](https://feedmcp.com/zh/apis/wechat/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `wechat.accounts.search` | `GET /v1/wechat/accounts/search` | **微信账号搜索**：通过微信搜一搜按关键词找公众号、服务号、视频号和小程序：原始 ID、微信号、名字、简介、头像、认证主体和账号类型，可只看其中一类 | $0.03 | [文档](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github) |
| `wechat.index.history` | `GET /v1/wechat/index/history` | **微信指数**：一个关键词最近 30 天每天的微信指数（微信对这个词在搜索、文章、朋友圈等处热度的综合评分） | $0.22 | [文档](https://feedmcp.com/zh/apis/wechat/index/history/?utm_source=github) |
| `wechat.keywords.related` | `GET /v1/wechat/keywords/related` | **微信搜一搜联想词**：在微信搜一搜里输入一个词时下拉框给出的联想词，约 10 个，按显示顺序 | $0.22 | [文档](https://feedmcp.com/zh/apis/wechat/keywords/related/?utm_source=github) |

## 微博 (Weibo)（8 个接口）

ID 获取说明：微博 ID 是微博链接里的数字或字母串；用户 ID 是主页链接 /u/ 后面的数字。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/weibo/](https://feedmcp.com/zh/apis/weibo/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `weibo.trends.list` | `GET /v1/weibo/trends/list` | **微博热搜榜**：微博热搜榜此刻的前 50 条：排名、热度和标签，可按实时、社会、文娱、科技、生活、体育、游戏分类看 | $0.003 | [文档](https://feedmcp.com/zh/apis/weibo/trends/list/?utm_source=github) |
| `weibo.posts.get` | `GET /v1/weibo/posts/get` | **单条微博**：一条微博的全文、发布时间、作者，以及转发、评论、点赞数 | $0.003 | [文档](https://feedmcp.com/zh/apis/weibo/posts/get/?utm_source=github) |
| `weibo.posts.comments.list` | `GET /v1/weibo/posts/comments/list` | **微博评论**：一条微博下的评论：内容、时间、评论者、点赞数，可翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/weibo/posts/comments/list/?utm_source=github) |
| `weibo.users.get` | `GET /v1/weibo/users/get` | **微博用户资料**：用户的昵称、简介、头像、认证，以及粉丝、关注、微博数 | $0.003 | [文档](https://feedmcp.com/zh/apis/weibo/users/get/?utm_source=github) |
| `weibo.users.posts.list` | `GET /v1/weibo/users/posts/list` | **微博用户发的微博**：一个用户发过的微博，从新到旧，可翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/weibo/users/posts/list/?utm_source=github) |
| `weibo.posts.search` | `GET /v1/weibo/posts/search` | **微博实时搜索**：按关键词搜最新的微博，可翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github) |
| `weibo.comments.replies.list` | `GET /v1/weibo/comments/replies/list` | **微博评论的回复**：一条微博评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/weibo/comments/replies/list/?utm_source=github) |
| `weibo.users.search` | `GET /v1/weibo/users/search` | **微博账号搜索**：按关键词找微博账号：UID、昵称、头像、主页链接和粉丝数，每页 20 个 | $0.003 | [文档](https://feedmcp.com/zh/apis/weibo/users/search/?utm_source=github) |

## 知乎 (Zhihu)（10 个接口）

ID 获取说明：问题 ID 是链接 /question/ 后面的数字，回答 ID 是 /answer/ 后面的数字；用户用主页链接 /people/ 后面那一串。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/zhihu/](https://feedmcp.com/zh/apis/zhihu/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `zhihu.posts.search` | `GET /v1/zhihu/posts/search` | **知乎内容搜索**：按关键词搜知乎的回答和文章，带赞同和评论数 | $0.003 | [文档](https://feedmcp.com/zh/apis/zhihu/posts/search/?utm_source=github) |
| `zhihu.trends.list` | `GET /v1/zhihu/trends/list` | **知乎热榜**：知乎此刻的热榜问题和热度 | $0.003 | [文档](https://feedmcp.com/zh/apis/zhihu/trends/list/?utm_source=github) |
| `zhihu.questions.get` | `GET /v1/zhihu/questions/get` | **知乎问题详情**：一个问题的标题、描述、话题，以及回答数、关注数、浏览量和评论数 | $0.003 | [文档](https://feedmcp.com/zh/apis/zhihu/questions/get/?utm_source=github) |
| `zhihu.questions.answers.list` | `GET /v1/zhihu/questions/answers/list` | **知乎问题下的回答**：一个问题下的回答：全文、作者、赞同、评论和收藏数，可按默认或时间排序 | $0.003 | [文档](https://feedmcp.com/zh/apis/zhihu/questions/answers/list/?utm_source=github) |
| `zhihu.answers.get` | `GET /v1/zhihu/answers/get` | **知乎回答详情**：一个回答的全文、作者、所属问题、发布和更新时间 | $0.003 | [文档](https://feedmcp.com/zh/apis/zhihu/answers/get/?utm_source=github) |
| `zhihu.answers.comments.list` | `GET /v1/zhihu/answers/comments/list` | **知乎回答的评论**：一个回答下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/zhihu/answers/comments/list/?utm_source=github) |
| `zhihu.users.get` | `GET /v1/zhihu/users/get` | **知乎用户资料**：用户的名字、一句话介绍、头像、认证，以及粉丝、回答、文章数和获赞数 | $0.003 | [文档](https://feedmcp.com/zh/apis/zhihu/users/get/?utm_source=github) |
| `zhihu.users.answers.list` | `GET /v1/zhihu/users/answers/list` | **知乎用户的回答**：一个用户写过的回答，从新到旧，带赞同和评论数，可翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/zhihu/users/answers/list/?utm_source=github) |
| `zhihu.comments.replies.list` | `GET /v1/zhihu/comments/replies/list` | **知乎评论的回复**：一条知乎评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/zhihu/comments/replies/list/?utm_source=github) |
| `zhihu.users.search` | `GET /v1/zhihu/users/search` | **知乎账号搜索**：按关键词找知乎账号：用户 ID、名字、一句话介绍、头像，以及关注者、获赞、回答和文章数，每页 20 个 | $0.003 | [文档](https://feedmcp.com/zh/apis/zhihu/users/search/?utm_source=github) |

## 快手 (Kuaishou)（8 个接口）

ID 获取说明：作品 ID 是分享链接里 photoId= 后面那串（3x 开头）；账号用数字用户 ID（作品作者里的 id）。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/kuaishou/](https://feedmcp.com/zh/apis/kuaishou/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `kuaishou.videos.search` | `GET /v1/kuaishou/videos/search` | **快手作品搜索**：按关键词搜快手作品，带播放、点赞和评论数 | $0.03 | [文档](https://feedmcp.com/zh/apis/kuaishou/videos/search/?utm_source=github) |
| `kuaishou.videos.get` | `GET /v1/kuaishou/videos/get` | **快手作品详情**：一条作品的文案、封面、时长、作者，以及播放、点赞、评论、分享和收藏数 | $0.003 | [文档](https://feedmcp.com/zh/apis/kuaishou/videos/get/?utm_source=github) |
| `kuaishou.videos.comments.list` | `GET /v1/kuaishou/videos/comments/list` | **快手作品评论**：一条作品下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/kuaishou/videos/comments/list/?utm_source=github) |
| `kuaishou.users.get` | `GET /v1/kuaishou/users/get` | **快手账号资料**：账号的昵称、快手号、简介、头像、认证，以及粉丝、关注、作品和获赞数 | $0.03 | [文档](https://feedmcp.com/zh/apis/kuaishou/users/get/?utm_source=github) |
| `kuaishou.users.videos.list` | `GET /v1/kuaishou/users/videos/list` | **快手账号的作品**：一个账号发过的作品，从新到旧，带播放量，可翻页 | $0.03 | [文档](https://feedmcp.com/zh/apis/kuaishou/users/videos/list/?utm_source=github) |
| `kuaishou.trends.list` | `GET /v1/kuaishou/trends/list` | **快手热榜**：快手此刻的热榜词和热度 | $0.003 | [文档](https://feedmcp.com/zh/apis/kuaishou/trends/list/?utm_source=github) |
| `kuaishou.videos.comments.replies.list` | `GET /v1/kuaishou/videos/comments/replies/list` | **快手评论的回复**：一条快手评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/kuaishou/videos/comments/replies/list/?utm_source=github) |
| `kuaishou.users.search` | `GET /v1/kuaishou/users/search` | **快手账号搜索**：按关键词找快手账号：数字用户 ID、昵称、头像、简介、认证，以及粉丝和作品数，每页 20 个 | $0.03 | [文档](https://feedmcp.com/zh/apis/kuaishou/users/search/?utm_source=github) |

## TikTok（15 个接口）

ID 获取说明：视频 ID 是视频链接 /video/ 后面的数字；账号用用户名（@ 后面那一串，不带 @）；TikTok Shop 商品用商品链接 /pdp/ 后面的数字，店铺用商品里的 shop.id。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/tiktok/](https://feedmcp.com/zh/apis/tiktok/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `tiktok.videos.search` | `GET /v1/tiktok/videos/search` | **TikTok 视频搜索**：按关键词搜视频，可按相关度或最多点赞排序，可限定发布时间和地区 | $0.003 | [文档](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github) |
| `tiktok.videos.get` | `GET /v1/tiktok/videos/get` | **TikTok 视频详情**：一条视频的文案、话题、封面、时长、作者，以及播放、点赞、评论、分享、收藏数 | $0.003 | [文档](https://feedmcp.com/zh/apis/tiktok/videos/get/?utm_source=github) |
| `tiktok.videos.comments.list` | `GET /v1/tiktok/videos/comments/list` | **TikTok 视频评论**：一条视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github) |
| `tiktok.users.get` | `GET /v1/tiktok/users/get` | **TikTok 账号资料**：账号的昵称、用户名、简介、头像、认证，以及粉丝、关注、作品和获赞数 | $0.003 | [文档](https://feedmcp.com/zh/apis/tiktok/users/get/?utm_source=github) |
| `tiktok.users.videos.list` | `GET /v1/tiktok/users/videos/list` | **TikTok 账号的视频**：一个账号发过的视频，从新到旧，可翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/tiktok/users/videos/list/?utm_source=github) |
| `tiktok.trends.list` | `GET /v1/tiktok/trends/list` | **TikTok 热门搜索**：TikTok 今天的热门搜索词 | $0.003 | [文档](https://feedmcp.com/zh/apis/tiktok/trends/list/?utm_source=github) |
| `tiktok.ads.search` | `GET /v1/tiktok/ads/search` | **TikTok 广告搜索**：按关键词或广告主名字搜 TikTok 公开广告库（在欧洲投放的广告）：广告主、文案、视频、首次和最近投放日期、触达人数区间，每页 12 条 | $0.006 | [文档](https://feedmcp.com/zh/apis/tiktok/ads/search/?utm_source=github) |
| `tiktok.ads.get` | `GET /v1/tiktok/ads/get` | **TikTok 广告详情**：TikTok 广告库里的一条广告：广告主、视频、封面、投放的国家、首次和最近投放日期、触达人数区间 | $0.006 | [文档](https://feedmcp.com/zh/apis/tiktok/ads/get/?utm_source=github) |
| `tiktok.shop.products.search` | `GET /v1/tiktok/shop/products/search` | **TikTok Shop 商品搜索**：按关键词搜 TikTok Shop 的商品：标题、价格、评分、评价数、销量、店铺和主图，可选国家，可往后翻页 | $0.006 | [文档](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github) |
| `tiktok.shop.products.get` | `GET /v1/tiktok/shop/products/get` | **TikTok Shop 商品详情**：一个 TikTok Shop 商品的标题、图片、价格、原价、销量、评分、评价数、类目，以及店铺的评分、粉丝数和总销量 | $0.006 | [文档](https://feedmcp.com/zh/apis/tiktok/shop/products/get/?utm_source=github) |
| `tiktok.shop.products.reviews.list` | `GET /v1/tiktok/shop/products/reviews/list` | **TikTok Shop 商品评价**：一个商品的买家评价：内容、星级、时间、买的规格、图片，以及是否已验证购买，每页约 10 条，可往后翻页 | $0.006 | [文档](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github) |
| `tiktok.shop.sellers.products.list` | `GET /v1/tiktok/shop/sellers/products/list` | **TikTok Shop 店铺的商品**：一个店铺在卖的商品：标题、价格、评分、评价数、销量和主图，可按销量或上新排序，每页 20 条 | $0.006 | [文档](https://feedmcp.com/zh/apis/tiktok/shop/sellers/products/list/?utm_source=github) |
| `tiktok.videos.comments.replies.list` | `GET /v1/tiktok/videos/comments/replies/list` | **TikTok 评论的回复**：一条 TikTok 评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/tiktok/videos/comments/replies/list/?utm_source=github) |
| `tiktok.users.search` | `GET /v1/tiktok/users/search` | **TikTok 账号搜索**：按关键词找 TikTok 账号：用户名、昵称、简介、头像、认证，以及粉丝、关注、作品和获赞数，每页 20 个 | $0.003 | [文档](https://feedmcp.com/zh/apis/tiktok/users/search/?utm_source=github) |
| `tiktok.videos.transcript.get` | `GET /v1/tiktok/videos/transcript/get` | **TikTok 视频字幕**：TikTok 视频说了什么：全文和带时间的分段；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） | $0.006 | [文档](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github) |

## YouTube（8 个接口）

ID 获取说明：视频 ID 是链接里 v= 后面的 11 位字符；频道用 UC 开头的频道 ID（视频和搜索结果里的 author.id），暂不支持 @用户名。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/youtube/](https://feedmcp.com/zh/apis/youtube/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `youtube.videos.search` | `GET /v1/youtube/videos/search` | **YouTube 视频搜索**：按关键词搜视频，可限定上传时间、语言和国家 | $0.003 | [文档](https://feedmcp.com/zh/apis/youtube/videos/search/?utm_source=github) |
| `youtube.videos.get` | `GET /v1/youtube/videos/get` | **YouTube 视频详情**：一个视频的标题、简介、关键词、时长、频道，以及播放、点赞、评论数和发布时间 | $0.003 | [文档](https://feedmcp.com/zh/apis/youtube/videos/get/?utm_source=github) |
| `youtube.videos.comments.list` | `GET /v1/youtube/videos/comments/list` | **YouTube 视频评论**：一个视频下的评论：内容、时间、评论者、点赞数和回复数，可按热门或最新排序 | $0.003 | [文档](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github) |
| `youtube.channels.get` | `GET /v1/youtube/channels/get` | **YouTube 频道资料**：频道的名字、简介、头像、国家、认证，以及订阅数、视频数和总播放量 | $0.003 | [文档](https://feedmcp.com/zh/apis/youtube/channels/get/?utm_source=github) |
| `youtube.channels.videos.list` | `GET /v1/youtube/channels/videos/list` | **YouTube 频道的视频**：一个频道发过的视频，从新到旧，带播放量，可翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/youtube/channels/videos/list/?utm_source=github) |
| `youtube.videos.comments.replies.list` | `GET /v1/youtube/videos/comments/replies/list` | **YouTube 评论的回复**：一条 YouTube 评论下面的回复：内容、时间、回复者和点赞数，可往后翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/youtube/videos/comments/replies/list/?utm_source=github) |
| `youtube.channels.search` | `GET /v1/youtube/channels/search` | **YouTube 频道搜索**：按关键词找 YouTube 频道：UC 开头的频道 ID、名字、@用户名、简介、头像和订阅数，每页 20 个 | $0.003 | [文档](https://feedmcp.com/zh/apis/youtube/channels/search/?utm_source=github) |
| `youtube.videos.transcript.get` | `GET /v1/youtube/videos/transcript/get` | **YouTube 视频字幕**：YouTube 视频的字幕全文和带时间的分段，可选语言；用平台自带字幕，不限视频长度 | $0.006 | [文档](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github) |

## Instagram（9 个接口）

ID 获取说明：帖子用链接 /p/ 或 /reel/ 后面的短码，也可以直接传链接；账号用用户名（不带 @）。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/instagram/](https://feedmcp.com/zh/apis/instagram/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `instagram.users.get` | `GET /v1/instagram/users/get` | **Instagram 账号资料**：账号的名字、用户名、简介、头像、外链、认证，以及粉丝和关注数 | $0.003 | [文档](https://feedmcp.com/zh/apis/instagram/users/get/?utm_source=github) |
| `instagram.users.posts.list` | `GET /v1/instagram/users/posts/list` | **Instagram 账号的帖子**：一个账号发过的帖子和 Reels，从新到旧，可翻页 | $0.006 | [文档](https://feedmcp.com/zh/apis/instagram/users/posts/list/?utm_source=github) |
| `instagram.posts.get` | `GET /v1/instagram/posts/get` | **Instagram 帖子详情**：一个帖子或 Reel 的文案、封面、作者，以及点赞、评论、转发和播放数 | $0.006 | [文档](https://feedmcp.com/zh/apis/instagram/posts/get/?utm_source=github) |
| `instagram.posts.comments.list` | `GET /v1/instagram/posts/comments/list` | **Instagram 帖子评论**：一个帖子下的评论：内容、时间、评论者、点赞数和回复数，可按最新或热门排序 | $0.006 | [文档](https://feedmcp.com/zh/apis/instagram/posts/comments/list/?utm_source=github) |
| `instagram.hashtags.posts.list` | `GET /v1/instagram/hashtags/posts/list` | **Instagram 话题下的帖子**：一个话题标签下的热门或最新帖子，可翻页 | $0.006 | [文档](https://feedmcp.com/zh/apis/instagram/hashtags/posts/list/?utm_source=github) |
| `instagram.reels.search` | `GET /v1/instagram/reels/search` | **Instagram Reels 搜索**：按关键词搜 Reels 短视频，带播放、点赞、评论和分享数 | $0.006 | [文档](https://feedmcp.com/zh/apis/instagram/reels/search/?utm_source=github) |
| `instagram.posts.comments.replies.list` | `GET /v1/instagram/posts/comments/replies/list` | **Instagram 评论的回复**：一条 Instagram 评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.006 | [文档](https://feedmcp.com/zh/apis/instagram/posts/comments/replies/list/?utm_source=github) |
| `instagram.users.search` | `GET /v1/instagram/users/search` | **Instagram 账号搜索**：按关键词找 Instagram 账号：用户名、名字、头像、认证和是否私密，一次约 50 个，没有下一页 | $0.006 | [文档](https://feedmcp.com/zh/apis/instagram/users/search/?utm_source=github) |
| `instagram.posts.transcript.get` | `GET /v1/instagram/posts/transcript/get` | **Instagram 视频字幕**：Instagram Reel 或视频帖说了什么：全文和带时间的分段；AI 转写，只做 2 分钟以内的视频 | $0.006 | [文档](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github) |

## X / Twitter（21 个接口）

ID 获取说明：帖子 ID 是链接 /status/ 后面的数字；账号用用户名（@ 后面那一串，不带 @）。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/x/](https://feedmcp.com/zh/apis/x/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `x.posts.search` | `GET /v1/x/posts/search` | **X 帖子搜索**：按关键词搜帖子，可看热门或最新，带浏览、点赞、转发、回复和收藏数 | $0.01 | [文档](https://feedmcp.com/zh/apis/x/posts/search/?utm_source=github) |
| `x.posts.get` | `GET /v1/x/posts/get` | **X 帖子详情**：一条帖子的正文、图片、作者，以及浏览、点赞、转发、引用、回复和收藏数 | $0.003 | [文档](https://feedmcp.com/zh/apis/x/posts/get/?utm_source=github) |
| `x.posts.replies.list` | `GET /v1/x/posts/replies/list` | **X 帖子的回复**：一条帖子下的回复：内容、时间、回复者、点赞数和回复数 | $0.003 | [文档](https://feedmcp.com/zh/apis/x/posts/replies/list/?utm_source=github) |
| `x.users.get` | `GET /v1/x/users/get` | **X 账号资料**：账号的名字、用户名、简介、头像、网站、认证类型，以及粉丝、关注和发帖数 | $0.003 | [文档](https://feedmcp.com/zh/apis/x/users/get/?utm_source=github) |
| `x.users.posts.list` | `GET /v1/x/users/posts/list` | **X 账号的帖子**：一个账号发过的帖子，从新到旧，带互动数，可翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/x/users/posts/list/?utm_source=github) |
| `x.trends.list` | `GET /v1/x/trends/list` | **X 热门趋势**：一个国家（或全球）此刻的 X 热门趋势，按排名返回最多 10 条 | $0.01 | [文档](https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github) |
| `x.users.followers.list` | `GET /v1/x/users/followers/list` | **X 账号的粉丝**：关注这个账号的人：用户名、名字、简介、头像、认证，以及他们的粉丝数和关注数，每页约 70 个，从新到旧 | $0.003 | [文档](https://feedmcp.com/zh/apis/x/users/followers/list/?utm_source=github) |
| `x.users.following.list` | `GET /v1/x/users/following/list` | **X 账号的关注**：这个账号关注的人：用户名、名字、简介、头像、粉丝数和发帖数，每页约 70 个 | $0.003 | [文档](https://feedmcp.com/zh/apis/x/users/following/list/?utm_source=github) |
| `x.posts.retweeters.list` | `GET /v1/x/posts/retweeters/list` | **X 帖子的转发者**：转发了这条帖子的账号：用户名、名字、粉丝数和发帖数，可往后翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/x/posts/retweeters/list/?utm_source=github) |
| `x.communities.get` | `GET /v1/x/communities/get` | **X 社区资料**：一个 X 社区的名字、介绍、横幅、主题、成员数和社区规则 | $0.003 | [文档](https://feedmcp.com/zh/apis/x/communities/get/?utm_source=github) |
| `x.communities.members.list` | `GET /v1/x/communities/members/list` | **X 社区成员**：一个社区的成员（第一批，约 20 个）：用户名、名字、头像、认证 | $0.003 | [文档](https://feedmcp.com/zh/apis/x/communities/members/list/?utm_source=github) |
| `x.communities.posts.list` | `GET /v1/x/communities/posts/list` | **X 社区的帖子**：一个社区里的帖子，按热门或最新，带浏览、点赞、回复、转发和引用数，可往后翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/x/communities/posts/list/?utm_source=github) |
| `x.lists.posts.list` | `GET /v1/x/lists/posts/list` | **X 列表的帖子**：一个列表（List）里所有成员发的帖子，从新到旧，每页约 100 条，可往后翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/x/lists/posts/list/?utm_source=github) |
| `x.lists.members.list` | `GET /v1/x/lists/members/list` | **X 列表的成员**：一个列表里收了哪些账号：用户名、名字、简介、粉丝数和发帖数，每页约 20 个 | $0.003 | [文档](https://feedmcp.com/zh/apis/x/lists/members/list/?utm_source=github) |
| `x.lists.followers.list` | `GET /v1/x/lists/followers/list` | **X 列表的关注者**：关注了这个列表的账号：用户名、名字、粉丝数和发帖数，每页约 20 个 | $0.003 | [文档](https://feedmcp.com/zh/apis/x/lists/followers/list/?utm_source=github) |
| `x.posts.quotes.list` | `GET /v1/x/posts/quotes/list` | **X 帖子的引用**：引用了这条帖子的帖子：正文、作者、时间，以及浏览、点赞、回复、转发数，每页约 20 条，从新到旧 | $0.0005/条（每次 $0.0005–0.01） | [文档](https://feedmcp.com/zh/apis/x/posts/quotes/list/?utm_source=github) |
| `x.users.mentions.list` | `GET /v1/x/users/mentions/list` | **X 账号被提及**：提到这个账号的帖子：正文、作者、时间和互动数，每页约 20 条，从新到旧 | $0.0005/条（每次 $0.0005–0.01） | [文档](https://feedmcp.com/zh/apis/x/users/mentions/list/?utm_source=github) |
| `x.posts.thread.list` | `GET /v1/x/posts/thread/list` | **X 对话串**：一条帖子所在的整个对话：它回复的上文和下面的回复，每页条数由 X 决定（常见 20–40 条，最多 50 条） | $0.0005/条（每次 $0.0005–0.025） | [文档](https://feedmcp.com/zh/apis/x/posts/thread/list/?utm_source=github) |
| `x.posts.article.get` | `GET /v1/x/posts/article/get` | **X 长文**：一条帖子附带的 X 长文（Article）：标题、全文、封面、作者，以及浏览、点赞、回复和引用数 | $0.003 | [文档](https://feedmcp.com/zh/apis/x/posts/article/get/?utm_source=github) |
| `x.users.search` | `GET /v1/x/users/search` | **X 账号搜索**：按关键词找 X 账号：用户名、名字、简介、头像、认证、粉丝数和发帖数，每页约 20 个 | $0.0006/条（每次 $0.0006–0.012） | [文档](https://feedmcp.com/zh/apis/x/users/search/?utm_source=github) |
| `x.posts.transcript.get` | `GET /v1/x/posts/transcript/get` | **X 视频字幕**：X 帖子里的视频说了什么，全文；AI 转写，只做 2 分钟以内的视频 | $0.006 | [文档](https://feedmcp.com/zh/apis/x/posts/transcript/get/?utm_source=github) |

## Threads（5 个接口）

ID 获取说明：帖子用链接（threads.com/@用户名/post/短码），也可以只传短码；账号用用户名（不带 @）。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/threads/](https://feedmcp.com/zh/apis/threads/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `threads.posts.search` | `GET /v1/threads/posts/search` | **Threads 帖子搜索**：按关键词搜帖子，带点赞、回复、转发和引用数 | $0.006 | [文档](https://feedmcp.com/zh/apis/threads/posts/search/?utm_source=github) |
| `threads.posts.get` | `GET /v1/threads/posts/get` | **Threads 帖子详情**：一条帖子的正文、图片、作者，以及点赞、回复、转发和引用数 | $0.006 | [文档](https://feedmcp.com/zh/apis/threads/posts/get/?utm_source=github) |
| `threads.posts.replies.list` | `GET /v1/threads/posts/replies/list` | **Threads 帖子的回复**：一条帖子下的第一批回复：内容、时间、回复者和点赞数 | $0.006 | [文档](https://feedmcp.com/zh/apis/threads/posts/replies/list/?utm_source=github) |
| `threads.users.get` | `GET /v1/threads/users/get` | **Threads 账号资料**：账号的名字、用户名、简介、头像、认证和粉丝数 | $0.006 | [文档](https://feedmcp.com/zh/apis/threads/users/get/?utm_source=github) |
| `threads.users.posts.list` | `GET /v1/threads/users/posts/list` | **Threads 账号的帖子**：一个账号最近发的帖子（一次给全，通常 15–30 条），带点赞、回复、转发和引用数 | $0.006 | [文档](https://feedmcp.com/zh/apis/threads/users/posts/list/?utm_source=github) |

## Telegram（3 个接口）

ID 获取说明：只支持公开频道：频道用 t.me/ 后面的用户名，消息用频道名加 t.me/频道名/ 后面的数字。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/telegram/](https://feedmcp.com/zh/apis/telegram/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `telegram.channels.get` | `GET /v1/telegram/channels/get` | **Telegram 频道资料**：公开频道的名字、简介、头像、认证，以及订阅数和图片、视频、链接数 | $0.003 | [文档](https://feedmcp.com/zh/apis/telegram/channels/get/?utm_source=github) |
| `telegram.channels.posts.list` | `GET /v1/telegram/channels/posts/list` | **Telegram 频道消息**：公开频道的消息，从新到旧，带浏览量和表情回应数，可往前翻页 | $0.003 | [文档](https://feedmcp.com/zh/apis/telegram/channels/posts/list/?utm_source=github) |
| `telegram.posts.get` | `GET /v1/telegram/posts/get` | **Telegram 单条消息**：公开频道里的一条消息：正文、图片或视频、浏览量和表情回应 | $0.003 | [文档](https://feedmcp.com/zh/apis/telegram/posts/get/?utm_source=github) |

## Reddit（6 个接口）

ID 获取说明：版块用 r/ 后面的名字（不带 r/）；帖子用帖子链接，或者链接 /comments/ 后面那串短 ID。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/reddit/](https://feedmcp.com/zh/apis/reddit/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `reddit.posts.search` | `GET /v1/reddit/posts/search` | **Reddit 帖子搜索**：全站按关键词搜帖子，带得分、评论数和所在版块，可按时间和热度排序 | $0.006 | [文档](https://feedmcp.com/zh/apis/reddit/posts/search/?utm_source=github) |
| `reddit.subreddits.posts.list` | `GET /v1/reddit/subreddits/posts/list` | **Reddit 版块的帖子**：一个版块的帖子，可按热门、最新、得分和上升排序，带得分和评论数 | $0.006 | [文档](https://feedmcp.com/zh/apis/reddit/subreddits/posts/list/?utm_source=github) |
| `reddit.posts.get` | `GET /v1/reddit/posts/get` | **Reddit 帖子详情**：一个帖子的标题、正文、作者、版块、得分、点赞比例和评论数 | $0.006 | [文档](https://feedmcp.com/zh/apis/reddit/posts/get/?utm_source=github) |
| `reddit.posts.comments.list` | `GET /v1/reddit/posts/comments/list` | **Reddit 帖子的评论**：一个帖子下的一级评论：内容、时间、作者和得分，可往后翻页 | $0.006 | [文档](https://feedmcp.com/zh/apis/reddit/posts/comments/list/?utm_source=github) |
| `reddit.subreddits.get` | `GET /v1/reddit/subreddits/get` | **Reddit 版块资料**：一个版块的介绍、图标、创建时间和每周活跃人数 | $0.006 | [文档](https://feedmcp.com/zh/apis/reddit/subreddits/get/?utm_source=github) |
| `reddit.posts.transcript.get` | `GET /v1/reddit/posts/transcript/get` | **Reddit 视频字幕**：Reddit 帖子里的视频说了什么，全文；用 Reddit 给自己托管的视频生成的字幕 | $0.006 | [文档](https://feedmcp.com/zh/apis/reddit/posts/transcript/get/?utm_source=github) |

## LinkedIn（8 个接口）

ID 获取说明：个人用主页链接 /in/ 后面那一串，公司用 /company/ 后面那一串；帖子用帖子链接，或者帖子 ID（activity 后面的数字）。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/linkedin/](https://feedmcp.com/zh/apis/linkedin/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `linkedin.posts.search` | `GET /v1/linkedin/posts/search` | **LinkedIn 帖子搜索**：按关键词找公开帖子，带作者、时间、点赞和评论数；结果来自搜索引擎收录的 LinkedIn 页面 | $0.006 | [文档](https://feedmcp.com/zh/apis/linkedin/posts/search/?utm_source=github) |
| `linkedin.posts.get` | `GET /v1/linkedin/posts/get` | **LinkedIn 帖子详情**：一条公开帖子的正文、作者、时间、点赞和评论数；视频帖带字幕 | $0.006 | [文档](https://feedmcp.com/zh/apis/linkedin/posts/get/?utm_source=github) |
| `linkedin.users.get` | `GET /v1/linkedin/users/get` | **LinkedIn 个人资料**：一个人的公开资料：名字、头像、地区、简介、关注人数，以及工作经历和教育 | $0.006 | [文档](https://feedmcp.com/zh/apis/linkedin/users/get/?utm_source=github) |
| `linkedin.companies.get` | `GET /v1/linkedin/companies/get` | **LinkedIn 公司主页**：公司的介绍、行业、规模、总部、官网、关注人数和员工数 | $0.006 | [文档](https://feedmcp.com/zh/apis/linkedin/companies/get/?utm_source=github) |
| `linkedin.companies.posts.list` | `GET /v1/linkedin/companies/posts/list` | **LinkedIn 公司发的帖子**：公司主页最近发的帖子：正文、时间和链接，每页 10 条，可往后翻页 | $0.006 | [文档](https://feedmcp.com/zh/apis/linkedin/companies/posts/list/?utm_source=github) |
| `linkedin.ads.search` | `GET /v1/linkedin/ads/search` | **LinkedIn 广告搜索**：按关键词或公司搜 LinkedIn 广告库：广告主、文案、标题、图片视频、广告类型和出资方，每页 24 条；可按国家筛选 | $0.006 | [文档](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github) |
| `linkedin.ads.get` | `GET /v1/linkedin/ads/get` | **LinkedIn 广告详情**：LinkedIn 广告库里的一条广告：广告主、文案、标题、图片视频、落地页、广告类型、出资方，以及有的话投放日期和展示量 | $0.006 | [文档](https://feedmcp.com/zh/apis/linkedin/ads/get/?utm_source=github) |
| `linkedin.posts.transcript.get` | `GET /v1/linkedin/posts/transcript/get` | **LinkedIn 视频字幕**：LinkedIn 帖子里的视频说了什么，全文；只在 LinkedIn 自己给视频生成了字幕时才有 | $0.006 | [文档](https://feedmcp.com/zh/apis/linkedin/posts/transcript/get/?utm_source=github) |

## Facebook（5 个接口）

ID 获取说明：公开主页用 facebook.com/ 后面的名字或数字 ID，也可以直接传主页链接；帖子用帖子链接。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/facebook/](https://feedmcp.com/zh/apis/facebook/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `facebook.pages.get` | `GET /v1/facebook/pages/get` | **Facebook 公开主页**：公开主页的名字、头像、简介、类别、官网、粉丝数和点赞数 | $0.006 | [文档](https://feedmcp.com/zh/apis/facebook/pages/get/?utm_source=github) |
| `facebook.pages.posts.list` | `GET /v1/facebook/pages/posts/list` | **Facebook 主页的帖子**：公开主页发的帖子：正文、时间、表情回应、评论、分享和播放数，每页 3 条，可往后翻页 | $0.006 | [文档](https://feedmcp.com/zh/apis/facebook/pages/posts/list/?utm_source=github) |
| `facebook.posts.get` | `GET /v1/facebook/posts/get` | **Facebook 帖子详情**：一条公开帖子的正文、图片、作者、时间，以及表情回应、评论、分享和播放数 | $0.006 | [文档](https://feedmcp.com/zh/apis/facebook/posts/get/?utm_source=github) |
| `facebook.posts.comments.list` | `GET /v1/facebook/posts/comments/list` | **Facebook 帖子的评论**：一条公开帖子下的评论：内容、时间、评论者、表情回应和回复数，每页 10 条 | $0.006 | [文档](https://feedmcp.com/zh/apis/facebook/posts/comments/list/?utm_source=github) |
| `facebook.posts.transcript.get` | `GET /v1/facebook/posts/transcript/get` | **Facebook 视频字幕**：Facebook 视频帖或 Reel 说了什么，全文；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） | $0.006 | [文档](https://feedmcp.com/zh/apis/facebook/posts/transcript/get/?utm_source=github) |

## Pinterest（3 个接口）

ID 获取说明：Pin 用链接 /pin/ 后面的数字，也可以直接传链接；画板用画板链接（pinterest.com/用户名/画板名/）。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/pinterest/](https://feedmcp.com/zh/apis/pinterest/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `pinterest.pins.search` | `GET /v1/pinterest/pins/search` | **Pinterest 搜索**：按关键词搜 Pin：标题、描述、图片和发布者，可往后翻页 | $0.006 | [文档](https://feedmcp.com/zh/apis/pinterest/pins/search/?utm_source=github) |
| `pinterest.pins.get` | `GET /v1/pinterest/pins/get` | **Pinterest Pin 详情**：一个 Pin 的标题、描述、图片、外链、发布者，以及收藏、转存、评论和分享数 | $0.006 | [文档](https://feedmcp.com/zh/apis/pinterest/pins/get/?utm_source=github) |
| `pinterest.boards.pins.list` | `GET /v1/pinterest/boards/pins/list` | **Pinterest 画板里的 Pin**：一个画板里的 Pin：标题、描述、图片、发布者和收藏数，可往后翻页 | $0.006 | [文档](https://feedmcp.com/zh/apis/pinterest/boards/pins/list/?utm_source=github) |

## Meta 广告库 (Meta Ad Library)（5 个接口）

ID 获取说明：广告用广告库链接里 id= 后面的数字；广告主用 Facebook 主页的数字 ID（广告里的 advertiser.id，或者用广告主搜索找）。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/meta/](https://feedmcp.com/zh/apis/meta/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `meta.ads.search` | `GET /v1/meta/ads/search` | **Meta 广告搜索**：按关键词搜 Meta 广告库（Facebook、Instagram 等）里的广告：广告主、文案、图片视频、落地页、投放起止日期和投放平台，每页 30 条 | $0.006 | [文档](https://feedmcp.com/zh/apis/meta/ads/search/?utm_source=github) |
| `meta.advertisers.ads.list` | `GET /v1/meta/advertisers/ads/list` | **Meta 广告主的广告**：一个广告主（Facebook 主页）在 Meta 广告库里的广告：文案、图片视频、落地页、投放起止日期和投放平台，每页 30 条 | $0.006 | [文档](https://feedmcp.com/zh/apis/meta/advertisers/ads/list/?utm_source=github) |
| `meta.ads.get` | `GET /v1/meta/ads/get` | **Meta 广告详情**：Meta 广告库里的一条广告：广告主、文案、标题、图片视频、落地页、投放起止日期、投放平台和是否还在投放 | $0.006 | [文档](https://feedmcp.com/zh/apis/meta/ads/get/?utm_source=github) |
| `meta.advertisers.search` | `GET /v1/meta/advertisers/search` | **Meta 广告主搜索**：按名字找广告主（Facebook 主页）：主页 ID、名字、类别、点赞数、认证和关联的 Instagram，每次最多 15 个 | $0.006 | [文档](https://feedmcp.com/zh/apis/meta/advertisers/search/?utm_source=github) |
| `meta.ads.transcript.get` | `GET /v1/meta/ads/transcript/get` | **Meta 广告视频字幕**：Meta 广告库里一条视频广告说了什么，全文；先用平台字幕，没有就 AI 转写（2 分钟以内的视频） | $0.006 | [文档](https://feedmcp.com/zh/apis/meta/ads/transcript/get/?utm_source=github) |

## Google 广告透明中心 (Google Ads Transparency)（3 个接口）

ID 获取说明：广告主用 AR 开头的 ID（用广告主搜索找），也可以直接用网站域名；广告用广告链接，或者「AR…/CR…」。在线调试：[feedmcp.apifox.cn](https://feedmcp.apifox.cn) · 官网平台页：[feedmcp.com/zh/apis/google/](https://feedmcp.com/zh/apis/google/?utm_source=github)

| 接口 ID | HTTP 路径 | 中文功能 | 单价 | 官网文档 |
|---|---|---|---|---|
| `google.advertisers.ads.list` | `GET /v1/google/advertisers/ads/list` | **Google 广告主的广告**：Google 广告透明中心里一个广告主的广告：格式（文字、图片、视频）、首次和最近投放时间、预览图，每页 40 条；可按国家和格式筛选 | $0.006 | [文档](https://feedmcp.com/zh/apis/google/advertisers/ads/list/?utm_source=github) |
| `google.ads.get` | `GET /v1/google/ads/get` | **Google 广告详情**：Google 广告透明中心里的一条广告：标题、描述、图片、格式、投放的国家，以及首次和最近投放时间 | $0.006 | [文档](https://feedmcp.com/zh/apis/google/ads/get/?utm_source=github) |
| `google.advertisers.search` | `GET /v1/google/advertisers/search` | **Google 广告主搜索**：按名字找 Google 广告透明中心里的广告主：广告主 ID、名字、所在国家和大约有多少条广告，每次最多 10 个 | $0.006 | [文档](https://feedmcp.com/zh/apis/google/advertisers/search/?utm_source=github) |
