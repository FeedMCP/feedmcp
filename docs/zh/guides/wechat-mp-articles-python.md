---
title: "用 Python 自动采集微信公众号历史文章、阅读点赞数与留言 | FeedMCP"
description: "免微信登录、免抓包：用 Python 自动监控竞品微信公众号更新并获取阅读数、点赞和精选留言。"
canonical: "https://feedmcp.com/zh/guides/wechat-mp-articles-python/"
---
[技术指南](../guides.md)


# 用 Python 自动采集微信公众号历史文章、阅读点赞数与留言

适合品牌运营和行业研究团队：通过 FeedMCP 的 4 个微信接口，用一份定时 Python 脚本就能自动同步竞品公众号新推文、阅读点赞数据和读者留言。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [微信账号搜索](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat/accounts/search` | $0.02 |
| [公众号历史文章](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_mp/accounts/articles/list` | $0.02 |
| [公众号文章全文](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_mp/articles/get` | $0.02 |
| [公众号文章阅读数和互动](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_mp/articles/stats` | $0.02 |
| [公众号文章留言](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_mp/articles/comments/list` | $0.02 |

## 实现步骤

### 1. 按名称搜索目标公众号

调用 `GET /v1/wechat/accounts/search`（$0.02）拿到公众号 ID。

### 2. 拉取最近发布的历史文章列表

调用 `GET /v1/wechat_mp/accounts/articles/list`（$0.02/页）获取最新文章 URL 和发布时间。

### 3. 对新文章按需抓正文和阅读点赞

只对尚未入库的新文章 URL 调用 `wechat_mp.articles.get`（$0.02）和 `wechat_mp.articles.stats`（$0.02）。

## 完整代码示例

```python
import os, requests

API = "https://api.feedmcp.com"
HEADERS = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}", "X-Max-Price": "0.02"}

article_url = "https://mp.weixin.qq.com/s/EXAMPLE_ARTICLE"
article = requests.get(f"{API}/v1/wechat_mp/articles/get", params={"url": article_url}, headers=HEADERS, timeout=30).json()
stats = requests.get(f"{API}/v1/wechat_mp/articles/stats", params={"url": article_url}, headers=HEADERS, timeout=30).json()

print("Title:", article["data"]["item"].get("title"))
print("Stats:", stats["data"]["item"])
```

## 费用估算

单篇公众号文章拉全文 + 阅读点赞统计共 **$0.04**；如果文章已删除返回 `not_found`，系统不扣费。

## 常见问题

### 跑完这份教程大概要花多少钱？

单篇公众号文章拉全文 + 阅读点赞统计共 **$0.04**；如果文章已删除返回 `not_found`，系统不扣费。

### 没有代码基础，能在 AI 里直接完成同样的事吗？

可以。把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)装进 Claude、Cursor 或 Cherry Studio 后，用自然语言即可完成同样的查询与汇总。

## 更多指南

- [小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 Python 调用抖音 API：拉热榜、抓评论与查星图达人报价](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [X（Twitter）按条计费省钱指南：如何以 $0.0003/条 搭建低成本监控流](https://feedmcp.com/zh/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [生产级 AI Agent 防花超指南：Key 上限、X-Max-Price 与 Idempotency-Key](https://feedmcp.com/zh/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides

---

> 在线文档：[https://feedmcp.com/zh/guides/wechat-mp-articles-python/](https://feedmcp.com/zh/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
