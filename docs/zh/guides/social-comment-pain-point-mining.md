---
title: "用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音） | FeedMCP"
description: "实战工作流：装好 FeedMCP MCP 后，如何用一段结构化 Prompt 让 Claude/Cursor 挖出高价值用户痛点。"
canonical: "https://feedmcp.com/zh/guides/social-comment-pain-point-mining/"
---
[技术指南](../guides.md)


# 用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）

写产品定位、广告文案或做独立开发选品时，最有价值的素材往往藏在竞品帖子和测评视频的评论区。用 FeedMCP 的 MCP 服务，不需要写代码就能让 Claude/Cursor 自动完成多平台 VOC（客户之声）调研。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [TikTok 视频评论](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/tiktok/videos/comments/list` | $0.002 |
| [Reddit 帖子的评论](https://feedmcp.com/zh/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/reddit/posts/comments/list` | $0.004 |
| [小红书笔记评论](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/xiaohongshu/notes/comments/list` | $0.02 |
| [抖音作品评论](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/videos/comments/list` | $0.002 |
| [YouTube 视频评论](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/youtube/videos/comments/list` | $0.002 |

## 实现步骤

### 1. 安装 FeedMCP 到 Claude Code 或 Cursor

按 [Claude Code](https://feedmcp.com/zh/integrations/claude-code/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) 或 [Cursor](https://feedmcp.com/zh/integrations/cursor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) 指南配置远程 MCP 并设置 Key 上限。

### 2. 让 AI 先免费查价再取数

在 Prompt 里要求 AI 先用 `find`/`describe` 报价并限定总预算（例如不超过 $0.10）。

### 3. 输出带原话引用的痛点聚类表

要求 AI 按「购买顾虑 / 竞品缺陷 / 未满足需求 / 高频提问」四类归纳，并附上高赞原话。

## 完整代码示例

```text
Use FeedMCP to research customer pain points for "portable espresso maker":
1. First check prices with find/describe and keep total spend under $0.08.
2. Search TikTok (1 call) and Reddit (1 call) for recent discussions, then pull 1-2 pages of comments from the top 3 posts on each platform.
3. Group findings into a table: Theme | Frequency | Representative Quote | Platform | Product/Copy Opportunity.
4. Cite "Data source: FeedMCP" and report actual total spend from meta.billing.
```

## 费用估算

上述一轮跨 TikTok + Reddit 的深度评论调研约 8–10 次调用，总计只需 **$0.024–$0.03**。

## 常见问题

### 跑完这份教程大概要花多少钱？

上述一轮跨 TikTok + Reddit 的深度评论调研约 8–10 次调用，总计只需 **$0.024–$0.03**。

### 没有代码基础，能在 AI 里直接完成同样的事吗？

可以。把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)装进 Claude、Cursor 或 Cherry Studio 后，用自然语言即可完成同样的查询与汇总。

## 更多指南

- [小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 Python 调用抖音 API：拉热榜、抓评论与查星图达人报价](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 Python 自动采集微信公众号历史文章、阅读点赞数与留言](https://feedmcp.com/zh/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [X（Twitter）按条计费省钱指南：如何以 $0.0003/条 搭建低成本监控流](https://feedmcp.com/zh/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [生产级 AI Agent 防花超指南：Key 上限、X-Max-Price 与 Idempotency-Key](https://feedmcp.com/zh/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides

---

> 在线文档：[https://feedmcp.com/zh/guides/social-comment-pain-point-mining/](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
