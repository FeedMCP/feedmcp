---
title: "跨平台竞品广告库检索 API（Meta / Google / TikTok / LinkedIn）（12 个接口，$0.006 起） | FeedMCP"
description: "一把 Key 查询 Meta 广告资料库、Google 广告透明中心、TikTok 广告库与创意中心、LinkedIn 广告库中的在投素材、文案与广告主信息。"
canonical: "https://feedmcp.com/zh/roles/ads/"
---
[数据接口](../apis.md) / [按数据类型](../roles.md)


# 跨平台竞品广告库检索 API（Meta / Google / TikTok / LinkedIn）

不用手工翻四个广告后台：FeedMCP 把 Meta Ad Library、Google Ads Transparency、TikTok Ads / Creative Center 和 LinkedIn Ads 统一为相同的 `ad` 对象（含文案、落地页、投放状态、展示区间与媒体链接），每次调用 **$0.006**，支持按关键词或广告主批量监测竞品投放。

## 全部 12 个接口与价格

| 平台 | 接口 | ID | 每次价格 |
| --- | --- | --- | --- |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok 广告搜索](https://feedmcp.com/zh/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.ads.search` | $0.006 |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [TikTok 广告详情](https://feedmcp.com/zh/apis/tiktok/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `tiktok.ads.get` | $0.006 |
| [LinkedIn](https://feedmcp.com/zh/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [LinkedIn 广告搜索](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `linkedin.ads.search` | $0.006 |
| [LinkedIn](https://feedmcp.com/zh/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [LinkedIn 广告详情](https://feedmcp.com/zh/apis/linkedin/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `linkedin.ads.get` | $0.006 |
| [Meta 广告库](https://feedmcp.com/zh/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Meta 广告搜索](https://feedmcp.com/zh/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `meta.ads.search` | $0.006 |
| [Meta 广告库](https://feedmcp.com/zh/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Meta 广告主的广告](https://feedmcp.com/zh/apis/meta/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `meta.advertisers.ads.list` | $0.006 |
| [Meta 广告库](https://feedmcp.com/zh/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Meta 广告详情](https://feedmcp.com/zh/apis/meta/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `meta.ads.get` | $0.006 |
| [Meta 广告库](https://feedmcp.com/zh/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Meta 广告主搜索](https://feedmcp.com/zh/apis/meta/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `meta.advertisers.search` | $0.006 |
| [Google 广告透明中心](https://feedmcp.com/zh/apis/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Google 广告主的广告](https://feedmcp.com/zh/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `google.advertisers.ads.list` | $0.006 |
| [Google 广告透明中心](https://feedmcp.com/zh/apis/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Google 广告详情](https://feedmcp.com/zh/apis/google/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `google.ads.get` | $0.006 |
| [Google 广告透明中心](https://feedmcp.com/zh/apis/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Google 广告主搜索](https://feedmcp.com/zh/apis/google/advertisers/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `google.advertisers.search` | $0.006 |
| [Meta 广告库](https://feedmcp.com/zh/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | [Meta 广告视频字幕](https://feedmcp.com/zh/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) | `meta.ads.transcript.get` | $0.006 |

## 在 AI（MCP）里直接这样说

将 FeedMCP 的 [远程 MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)（`https://api.feedmcp.com/mcp`）添加到 Claude Code、Cursor、WorkBuddy 或 DeepSeek 后，可以直接说：

> 搜索 Meta 广告库、Google 广告透明中心和 TikTok 广告库里某竞品最近在投的广告，总结主打卖点与落地页路径

## 常见问题

### 跨平台竞品广告库检索 API（Meta / Google / TikTok / LinkedIn）覆盖哪些平台？多少钱一次？

共包含 **12 个跨平台统一接口**，单次调用 **$0.006 起**，按次付费、无月费，失败或超时不扣费。新用户注册即送 $0.10 免费试用额度。

### 不同平台返回的字段格式一样吗？

一样。FeedMCP 已把不同平台的原始数据清洗为统一的 [标准返回对象](https://feedmcp.com/zh/docs/objects/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)，你的代码或 AI Agent 无需为每个平台单独写解析器。

## 其他数据类型

- [跨平台社媒评论与楼中楼回复提取 API](https://feedmcp.com/zh/roles/comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [短视频与长视频字幕/逐字稿提取 API](https://feedmcp.com/zh/roles/transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [全网实时热搜榜与关键词趋势指数 API](https://feedmcp.com/zh/roles/trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [达人营销与博主报价 API（抖音星图 & 小红书蒲公英）](https://feedmcp.com/zh/roles/creators/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [多平台社媒关键词搜索与品牌提及监测 API](https://feedmcp.com/zh/roles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
- [电商商品与买家评价 API（京东、1688、拼多多、闲鱼、亚马逊、eBay、TikTok Shop 等）](https://feedmcp.com/zh/roles/ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)

---

网页版: https://feedmcp.com/zh/roles/ads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles

---

> 在线文档：[https://feedmcp.com/zh/roles/ads/](https://feedmcp.com/zh/roles/ads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-roles)
