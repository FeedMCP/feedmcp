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
| [微信账号搜索](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat/accounts/search` | $0.03（自动选择备用线路时 $0.05） |
| [公众号历史文章](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_mp/accounts/articles/list` | $0.03（自动选择备用线路时 $0.06） |
| [公众号文章全文](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_mp/articles/get` | $0.03（自动选择备用线路时 $0.05 / $0.06 / $0.08） |
| [公众号文章阅读数和互动](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_mp/articles/stats` | $0.03（自动选择备用线路时 $0.05） |
| [公众号文章留言](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_mp/articles/comments/list` | $0.03 |

## 实现步骤

### 1. 按名称搜索目标公众号

调用 `GET /v1/wechat/accounts/search`（$0.03）拿到公众号 ID。

### 2. 拉取最近发布的历史文章列表

调用 `GET /v1/wechat_mp/accounts/articles/list`（$0.03/页）获取最新文章 URL 和发布时间。

### 3. 对新文章按需抓正文和阅读点赞

只对尚未入库的新文章 URL 调用 `wechat_mp.articles.get`（$0.03）和 `wechat_mp.articles.stats`（$0.03）。

## 完整代码示例

```python
import os, requests

API = "https://api.feedmcp.com"
HEADERS = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}", "X-Max-Price": "0.03"}

article_url = "https://mp.weixin.qq.com/s/EXAMPLE_ARTICLE"
article = requests.get(f"{API}/v1/wechat_mp/articles/get", params={"url": article_url}, headers=HEADERS, timeout=30).json()
stats = requests.get(f"{API}/v1/wechat_mp/articles/stats", params={"url": article_url}, headers=HEADERS, timeout=30).json()

print("Title:", article["data"]["item"].get("title"))
print("Stats:", stats["data"]["item"])
```

> **更省代码的方式**：也可以直接安装官方零依赖 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）调用 `client.call()`、`client.paginate()` 与跨平台 `client.search_posts()`，或在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) / [GitHub 194 接口单页速查](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md) 中直接查阅和试调参数。

## 费用估算

按基础价计算，示例一轮约 **$0.06**。分页和备用线路会影响总价，实际费用见 meta.billing。

## 常见问题

### 跑完这份教程大概要花多少钱？

按基础价计算，示例一轮约 **$0.06**。分页和备用线路会影响总价，实际费用见 meta.billing。

### 没有代码基础，能在 AI 里直接完成同样的事吗？

可以。把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)装进 ChatGPT、Claude（支持 OAuth 免 Key 登录）、Cursor 或 Cherry Studio 后，用自然语言即可完成同样的查询与汇总。

## 更多指南

- [小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [抖音有 API 吗？用 Python 关键词搜视频、抓评论与查播放点赞（2026）](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [B 站有 API 吗？用 Python 搜视频、拉播放投币收藏与导出评论 CSV（2026）](https://feedmcp.com/zh/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [微博有 API 吗？用 Python 实时搜微博、抓评论与拉微博热搜榜（2026）](https://feedmcp.com/zh/guides/weibo-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [知乎有 API 吗？用 Python 搜问题回答、读回答全文与采集评论（2026）](https://feedmcp.com/zh/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [微信视频号有 API 吗？用 Python 定期跟踪账号作品、评论与直播回放（2026）](https://feedmcp.com/zh/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [X（Twitter）按条计费省钱指南：如何以 $0.0005/条 搭建低成本监控流](https://feedmcp.com/zh/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [AI Agent 调用社媒数据 API 与 MCP 防花超：每个 Key 花费上限、单次限价、失败不扣费](https://feedmcp.com/zh/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [电商选品怎么每天批量看抖音和小红书的关键词热度与爆款数据？（2026）](https://feedmcp.com/zh/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [抖音星图 + 小红书蒲公英达人怎么放一张表筛选？粉丝、报价、互动率与粉丝画像 API（2026）](https://feedmcp.com/zh/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [消费品牌声量周报怎么用 API 自动生成？小红书、微博、公众号讨论量 + 微信指数（2026）](https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [YouTube API Python 教程（2026）：绕过 10,000 配额、提取视频字幕与楼中楼评论](https://feedmcp.com/zh/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [LinkedIn 公开数据与广告库 API Python 教程（2026）：免登录、免 Cookie 合规采集](https://feedmcp.com/zh/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Reddit API Python 教程（2026）：按次自助关键词搜索、版块热帖与评论监控](https://feedmcp.com/zh/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides

---

> 在线文档：[https://feedmcp.com/zh/guides/wechat-mp-articles-python/](https://feedmcp.com/zh/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
