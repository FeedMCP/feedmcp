---
title: "多平台社媒关键词搜索与品牌提及监测 API（37 个接口，$0.0006 起） | FeedMCP"
description: "按关键词在小红书、抖音、快手、微信、微博、知乎、B 站、TikTok、YouTube、Instagram、X、Reddit、LinkedIn、Pinterest 等平台搜索帖子、视频与账号。"
canonical: "https://feedmcp.com/zh/roles/search/"
---
[数据接口](../apis.md) / [按数据类型](../roles.md)


# 多平台社媒关键词搜索与品牌提及监测 API

想看全网在怎么讨论你的品牌、竞品或某个新品类？使用各平台的 `*.search` 接口，一次请求即可按综合热度、最新发布或最多点赞检索公开帖子与账号，所有结果均采用统一的 `post` 或 `account` 对象结构返回。

## 全部 37 个接口与价格

| 平台 | 接口 | ID | 每次价格 |
| --- | --- | --- | --- |
| [小红书](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [小红书笔记搜索](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xiaohongshu.notes.search` | $0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12） |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [抖音视频搜索](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.videos.search` | $0.03 |
| [微博](https://feedmcp.com/zh/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [微博实时搜索](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `weibo.posts.search` | $0.003 |
| [B 站](https://feedmcp.com/zh/apis/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [B 站视频搜索](https://feedmcp.com/zh/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `bilibili.videos.search` | $0.003 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok 视频搜索](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.videos.search` | $0.003 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok 广告搜索](https://feedmcp.com/zh/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.ads.search` | $0.006 |
| [YouTube](https://feedmcp.com/zh/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [YouTube 视频搜索](https://feedmcp.com/zh/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `youtube.videos.search` | $0.003 |
| [Instagram](https://feedmcp.com/zh/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Instagram Reels 搜索](https://feedmcp.com/zh/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `instagram.reels.search` | $0.006 |
| [X（Twitter）](https://feedmcp.com/zh/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [X 帖子搜索](https://feedmcp.com/zh/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `x.posts.search` | $0.01 |
| [Threads](https://feedmcp.com/zh/apis/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Threads 帖子搜索](https://feedmcp.com/zh/apis/threads/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `threads.posts.search` | $0.006 |
| [Reddit](https://feedmcp.com/zh/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Reddit 帖子搜索](https://feedmcp.com/zh/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `reddit.posts.search` | $0.006 |
| [LinkedIn](https://feedmcp.com/zh/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [LinkedIn 帖子搜索](https://feedmcp.com/zh/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `linkedin.posts.search` | $0.006 |
| [LinkedIn](https://feedmcp.com/zh/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [LinkedIn 广告搜索](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `linkedin.ads.search` | $0.006 |
| [Pinterest](https://feedmcp.com/zh/apis/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Pinterest 搜索](https://feedmcp.com/zh/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `pinterest.pins.search` | $0.006 |
| [Meta 广告库](https://feedmcp.com/zh/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Meta 广告搜索](https://feedmcp.com/zh/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `meta.ads.search` | $0.006 |
| [Meta 广告库](https://feedmcp.com/zh/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Meta 广告主搜索](https://feedmcp.com/zh/apis/meta/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `meta.advertisers.search` | $0.006 |
| [Google 广告透明中心](https://feedmcp.com/zh/apis/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Google 广告主搜索](https://feedmcp.com/zh/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `google.advertisers.search` | $0.006 |
| [快手](https://feedmcp.com/zh/apis/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [快手作品搜索](https://feedmcp.com/zh/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `kuaishou.videos.search` | $0.03 |
| [知乎](https://feedmcp.com/zh/apis/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [知乎内容搜索](https://feedmcp.com/zh/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `zhihu.posts.search` | $0.003 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok 账号搜索](https://feedmcp.com/zh/apis/tiktok/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.users.search` | $0.003 |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [抖音账号搜索](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.users.search` | $0.003 |
| [小红书](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [小红书账号搜索](https://feedmcp.com/zh/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xiaohongshu.users.search` | $0.03 |
| [快手](https://feedmcp.com/zh/apis/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [快手账号搜索](https://feedmcp.com/zh/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `kuaishou.users.search` | $0.03 |
| [知乎](https://feedmcp.com/zh/apis/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [知乎账号搜索](https://feedmcp.com/zh/apis/zhihu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `zhihu.users.search` | $0.003 |
| [微博](https://feedmcp.com/zh/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [微博账号搜索](https://feedmcp.com/zh/apis/weibo/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `weibo.users.search` | $0.003 |
| [Instagram](https://feedmcp.com/zh/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Instagram 账号搜索](https://feedmcp.com/zh/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `instagram.users.search` | $0.006 |
| [YouTube](https://feedmcp.com/zh/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [YouTube 频道搜索](https://feedmcp.com/zh/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `youtube.channels.search` | $0.003 |
| [B 站](https://feedmcp.com/zh/apis/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [B 站账号搜索](https://feedmcp.com/zh/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `bilibili.users.search` | $0.003 |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [星图达人搜索](https://feedmcp.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.xingtu.creators.search` | $0.006 |
| [小红书](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [蒲公英博主搜索](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xiaohongshu.pgy.creators.search` | $0.06 |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [巨量算数高指数视频](https://feedmcp.com/zh/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.index.videos.search` | $0.003 |
| [微信公众号](https://feedmcp.com/zh/apis/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [公众号文章搜索](https://feedmcp.com/zh/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `wechat_mp.articles.search` | $0.03（自动选择备用线路时 $0.11） |
| [视频号](https://feedmcp.com/zh/apis/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [视频号视频搜索](https://feedmcp.com/zh/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `wechat_channels.videos.search` | $0.03（自动选择备用线路时 $0.11） |
| [微信搜一搜](https://feedmcp.com/zh/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [微信账号搜索](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `wechat.accounts.search` | $0.03（自动选择备用线路时 $0.05） |
| [X（Twitter）](https://feedmcp.com/zh/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [X 账号搜索](https://feedmcp.com/zh/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `x.users.search` | $0.0006/条（每次 $0.0006–0.012） |
| [1688](https://feedmcp.com/zh/apis/alibaba1688/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [1688 工厂搜索](https://feedmcp.com/zh/apis/alibaba1688/factories/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `alibaba1688.factories.search` | $0.025 |
| [Google 搜索](https://feedmcp.com/zh/apis/google_search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Google 搜索结果](https://feedmcp.com/zh/apis/google_search/results/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `google_search.results.search` | $0.003 |

## 在 AI（MCP）里直接这样说

将 FeedMCP 的 [远程 MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)（`https://api.feedmcp.com/mcp`）添加到 Claude Code、Cursor、WorkBuddy 或 DeepSeek 后，可以直接说：

> 在小红书、抖音、微博、知乎、X 和 Reddit 上分别搜索我们品牌的最新提及，按正面夸奖和负面吐槽汇总成周报

## 常见问题

### 多平台社媒关键词搜索与品牌提及监测 API覆盖哪些平台？多少钱一次？

共包含 **37 个跨平台统一接口**，单次调用 **$0.0006 起**，按次付费、无月费，失败或超时不扣费。新用户注册即送 $0.10 免费试用额度。

### 不同平台返回的字段格式一样吗？

一样。FeedMCP 已把不同平台的原始数据清洗为统一的 [标准返回对象](https://feedmcp.com/zh/docs/objects/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)，你的代码或 AI Agent 无需为每个平台单独写解析器。

## 其他数据类型

- [跨平台社媒评论与楼中楼回复提取 API](https://feedmcp.com/zh/roles/comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [短视频与长视频字幕/逐字稿提取 API](https://feedmcp.com/zh/roles/transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [全网实时热搜榜与关键词趋势指数 API](https://feedmcp.com/zh/roles/trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [跨平台竞品广告库检索 API（Meta / Google / TikTok / LinkedIn）](https://feedmcp.com/zh/roles/ads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [达人营销与博主报价 API（抖音星图 & 小红书蒲公英）](https://feedmcp.com/zh/roles/creators/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [电商商品与买家评价 API（京东、1688、拼多多、闲鱼、亚马逊、eBay、TikTok Shop 等）](https://feedmcp.com/zh/roles/ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)

---

网页版: https://feedmcp.com/zh/roles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles

---

> 在线文档：[https://feedmcp.com/zh/roles/search/](https://feedmcp.com/zh/roles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
