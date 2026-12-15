---
title: "X（Twitter）官方 API 价格对比（2026）：官方按资源计费与 FeedMCP 按次计费 | FeedMCP"
description: "比较 X 官方按资源计费与 FeedMCP 的搜索、帖子和对话串单价。官方读帖 $0.005/条，FeedMCP 搜索 $0.005/页。"
canonical: "https://feedmcp.com/zh/compare/x-twitter-data-api/"
---
[方案对比](../compare.md)


# X（Twitter）官方 API 价格对比（2026）：官方按资源计费与 FeedMCP 按次计费

X 官方 API 采用按量预购点数，普通读帖 $0.005/条，读取用户资料 $0.010/个。FeedMCP 专注公开数据的读取，搜索按页 $0.005，引用、提及和对话串按返回条数计费。两边的每千条成本受搜索分页、结果数量和重复读取规则影响。

## 3 行代码测试按次付费 X API（$0.005/次）

注册即送 **$0.10 免费额度**（免绑卡，可调 20 次 X 关键词搜索），支持 REST API 与远程 MCP（`https://api.feedmcp.com/mcp`）：

```bash
# 搜索 X 推文（固定 $0.005/次，失败不收费）
curl "https://api.feedmcp.com/v1/x/posts/search?keyword=openai+api" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.005"

# 读取完整对话串（按条计费 $0.0003/条，单次上限 $0.015）
curl "https://api.feedmcp.com/v1/x/posts/thread/list?id=1937965171194167625" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.015"
```

## 核心维度对比

| 任务 | X 官方 API | FeedMCP |
| --- | --- | --- |
| 搜索 1,000 条不同的推文 | $5.00（$0.005/条） | 约 $0.25，按每页返回 20 条、50 页计算 |
| 读取 1,000 条引用或对话串记录 | $5.00（按计费的推文资源计） | $0.30（$0.0003/条） |
| 发布普通推文 | $0.015/次 | 仅提供公开数据读取 |

## 什么时候适合用 FeedMCP

- 给 AI Agent、监测脚本或研究工具读取公开推文，并需要按页计费和单次限价。
- 用同一个 API Key 接入 X、Reddit、YouTube 等不同平台的公开数据。

## 什么时候更适合其他方案

- 应用需要发布推文、处理私信或接入官方实时流时，使用 X 官方 API。

## 进一步了解

- [官方 API 当前价格与限制](https://feedmcp.com/zh/official-api-pricing/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [X 全部接口](https://feedmcp.com/zh/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [X 按条计费指南](https://feedmcp.com/zh/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)

## 常见问题

### X 官方 API 现在怎么计费？

官方按读取的资源或写入请求扣除预购点数。普通推文读取 $0.005/条，具体费率与权限以 X Developer Console 为准。

### FeedMCP 读取 1,000 条推文大概多少？

搜索每页 $0.005，若每页返回 20 条，1,000 条约 $0.25。引用、提及和对话串按 $0.0003/条计费。

### 可以先免费对比体验 FeedMCP 的数据质量吗？

可以。在[控制台](https://feedmcp.com/zh/console/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)用邮箱注册即送 $0.10 免费额度（不用绑卡），足够调 50 次 $0.002 接口或 5 次 $0.02 接口；目录、价格和状态查询永久免费。

## 更多对比

- [2026 社媒数据 API 与 MCP 哪家好：FeedMCP、DataXAPI、Qovia、AIsa 与原始接口方案对比](https://feedmcp.com/zh/compare/best-social-media-data-apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [原始社媒 API 与 FeedMCP 怎么选？统一返回格式、MCP 与费用控制](https://feedmcp.com/zh/compare/raw-social-apis-vs-feedmcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [社媒数据 MCP 服务器对比（2026）：FeedMCP、TikHub、JustOneAPI、浏览器 MCP 与开源爬虫 MCP 怎么选](https://feedmcp.com/zh/compare/social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [小红书数据接口怎么选？官方开放平台、MediaCrawler、SaaS 工具与 FeedMCP 对比](https://feedmcp.com/zh/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [微信公众号数据接口对比：官方 MP API、wewe-rss、新榜与 FeedMCP 怎么选？](https://feedmcp.com/zh/compare/wechat-mp-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [抖音数据采集 API 哪家好（2026）？官方开放平台、第三方 API、自建爬虫与 FeedMCP 对比](https://feedmcp.com/zh/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [社媒数据接入选 MCP 还是 REST API？什么时候用哪一种](https://feedmcp.com/zh/compare/mcp-vs-rest-api-for-social-data/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [FeedMCP 和 TikHub 怎么选？多平台社交媒体数据 API 对比：价格、平台、MCP 与跨平台搜索](https://feedmcp.com/zh/compare/feedmcp-vs-tikhub/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [FeedMCP 和 JustOneAPI 怎么选？社交媒体与电商数据 API 对比：平台、价格、跨平台搜索](https://feedmcp.com/zh/compare/feedmcp-vs-justoneapi/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [2026 海外六大社媒托管 MCP 对比：FeedMCP vs SocialAPI、SocialCrawl、SocialTap 与 Apify](https://feedmcp.com/zh/compare/western-social-media-mcp-servers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [2026 第三方 YouTube 数据 API 对比：突破每日 10,000 配额限制、提取公开字幕与楼中楼评论](https://feedmcp.com/zh/compare/youtube-data-api-alternatives/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [2026 免授权公开 Instagram 数据 API 对比：Reels 关键词搜索、Hashtag、主页与二级评论](https://feedmcp.com/zh/compare/instagram-public-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
- [2026 商用 TikTok 数据 API 对比：替代限学术的官方 Research API（视频搜索、热搜、评论、Shop 与欧洲广告库）](https://feedmcp.com/zh/compare/tiktok-commercial-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)

---

网页版: https://feedmcp.com/zh/compare/x-twitter-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare

---

> 在线文档：[https://feedmcp.com/zh/compare/x-twitter-data-api/](https://feedmcp.com/zh/compare/x-twitter-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-compare)
