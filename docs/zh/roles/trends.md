---
title: "全网实时热搜榜与关键词趋势指数 API（24 个接口，$0.003 起） | FeedMCP"
description: "获取抖音、微博、小红书、B 站、知乎、快手、X（Twitter）、Reddit 实时热搜榜，以及抖音巨量算数与微信指数历史趋势。"
canonical: "https://feedmcp.com/zh/roles/trends/"
---
[数据接口](../apis.md) / [按数据类型](../roles.md)


# 全网实时热搜榜与关键词趋势指数 API

把全网热点接进你的 AI 日报或选题工作流：一次调用（$0.003 起）即可拿到各平台当下热搜榜词条与热度值；配合抖音巨量算数（`douyin.index.*`）和微信指数（`wechat.index.history`），还能定量对比关键词的历史热度走势与搜索人群画像。

## 全部 24 个接口与价格

| 平台 | 接口 | ID | 每次价格 |
| --- | --- | --- | --- |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [抖音热榜](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.trends.list` | $0.003 |
| [微博](https://feedmcp.com/zh/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [微博热搜榜](https://feedmcp.com/zh/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `weibo.trends.list` | $0.003 |
| [B 站](https://feedmcp.com/zh/apis/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [B 站热搜](https://feedmcp.com/zh/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `bilibili.trends.list` | $0.003 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok 热门搜索](https://feedmcp.com/zh/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.trends.list` | $0.003 |
| [X（Twitter）](https://feedmcp.com/zh/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [X 热门趋势](https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `x.trends.list` | $0.01 |
| [快手](https://feedmcp.com/zh/apis/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [快手热榜](https://feedmcp.com/zh/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `kuaishou.trends.list` | $0.003 |
| [知乎](https://feedmcp.com/zh/apis/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [知乎热榜](https://feedmcp.com/zh/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `zhihu.trends.list` | $0.003 |
| [小红书](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [蒲公英关键词关联词](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xiaohongshu.pgy.keywords.related` | $0.06 |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [巨量算数关键词指数](https://feedmcp.com/zh/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.index.keywords.history` | $0.01 |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [巨量算数关联词](https://feedmcp.com/zh/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.index.keywords.related` | $0.003 |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [巨量算数关键词人群画像](https://feedmcp.com/zh/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.index.keywords.audience.get` | $0.003 |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [巨量算数实时热点](https://feedmcp.com/zh/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.index.trends.list` | $0.003 |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [巨量算数高指数视频](https://feedmcp.com/zh/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.index.videos.search` | $0.003 |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [巨量算数达人核心指标](https://feedmcp.com/zh/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.index.creators.metrics` | $0.003 |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [巨量算数达人粉丝画像](https://feedmcp.com/zh/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.index.creators.audience.get` | $0.003 |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [巨量算数达人热门视频](https://feedmcp.com/zh/apis/douyin/index/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `douyin.index.creators.videos.list` | $0.003 |
| [微信搜一搜](https://feedmcp.com/zh/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [微信账号搜索](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `wechat.accounts.search` | $0.03（自动选择备用线路时 $0.05） |
| [微信搜一搜](https://feedmcp.com/zh/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [微信指数](https://feedmcp.com/zh/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `wechat.index.history` | $0.22 |
| [微信搜一搜](https://feedmcp.com/zh/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [微信搜一搜联想词](https://feedmcp.com/zh/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `wechat.keywords.related` | $0.22 |
| [闲鱼](https://feedmcp.com/zh/apis/xianyu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [闲鱼热搜词](https://feedmcp.com/zh/apis/xianyu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `xianyu.trends.list` | $0.003 |
| [Google 搜索](https://feedmcp.com/zh/apis/google_search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Google 相关问题和相关搜索](https://feedmcp.com/zh/apis/google_search/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `google_search.keywords.related.list` | $0.003 |
| [Google 趋势](https://feedmcp.com/zh/apis/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Google 搜索联想词](https://feedmcp.com/zh/apis/google_trends/suggestions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `google_trends.suggestions.list` | $0.003 |
| [Google 趋势](https://feedmcp.com/zh/apis/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Google 热搜榜](https://feedmcp.com/zh/apis/google_trends/trending/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `google_trends.trending.list` | $0.003 |
| [Google 趋势](https://feedmcp.com/zh/apis/google_trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Google 趋势相关词](https://feedmcp.com/zh/apis/google_trends/keywords/related/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `google_trends.keywords.related.list` | $0.003 |

## 在 AI（MCP）里直接这样说

将 FeedMCP 的 [远程 MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)（`https://api.feedmcp.com/mcp`）添加到 Claude Code、Cursor、WorkBuddy 或 DeepSeek 后，可以直接说：

> 拉取今天抖音、微博、小红书、B 站和 X 的实时热搜榜前 15 名，找出跨平台重合的热点话题

## 常见问题

### 全网实时热搜榜与关键词趋势指数 API覆盖哪些平台？多少钱一次？

共包含 **24 个跨平台统一接口**，单次调用 **$0.003 起**，按次付费、无月费，失败或超时不扣费。新用户注册即送 $0.10 免费试用额度。

### 不同平台返回的字段格式一样吗？

一样。FeedMCP 已把不同平台的原始数据清洗为统一的 [标准返回对象](https://feedmcp.com/zh/docs/objects/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)，你的代码或 AI Agent 无需为每个平台单独写解析器。

## 其他数据类型

- [跨平台社媒评论与楼中楼回复提取 API](https://feedmcp.com/zh/roles/comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [短视频与长视频字幕/逐字稿提取 API](https://feedmcp.com/zh/roles/transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [跨平台竞品广告库检索 API（Meta / Google / TikTok / LinkedIn）](https://feedmcp.com/zh/roles/ads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [达人营销与博主报价 API（抖音星图 & 小红书蒲公英）](https://feedmcp.com/zh/roles/creators/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [多平台社媒关键词搜索与品牌提及监测 API](https://feedmcp.com/zh/roles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [电商商品与买家评价 API（京东、1688、拼多多、闲鱼、亚马逊、eBay、TikTok Shop 等）](https://feedmcp.com/zh/roles/ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)

---

网页版: https://feedmcp.com/zh/roles/trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles

---

> 在线文档：[https://feedmcp.com/zh/roles/trends/](https://feedmcp.com/zh/roles/trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
