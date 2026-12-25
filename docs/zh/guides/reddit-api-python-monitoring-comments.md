---
title: "Reddit API Python 教程（2026）：按次自助关键词搜索、版块热帖与评论监控 | FeedMCP"
description: "免 Reddit 官方商业审批与月费：用 Python 按次调用全站关键词搜索、Subreddit hot/rising 榜单、帖子评论与视频字幕（$0.006/次起），失败不收费，支持 MCP 接入。"
canonical: "https://feedmcp.com/zh/guides/reddit-api-python-monitoring-comments/"
---
[技术指南](../guides.md)


# Reddit API Python 教程（2026）：按次自助关键词搜索、版块热帖与评论监控

Reddit 收紧免费 Data API 商业许可后，中小 SaaS 与 AI Agent 开发者很难快速自助拿到稳定的全站搜索与版块监控接口。本指南用 Python 调用 FeedMCP 的 6 个 Reddit 公开数据端点（$0.006/次起、无月费、无需 Reddit OAuth 审批），实现全站关键词监控、指定 Subreddit 的 `hot`/`rising` 趋势捕捉以及热门帖子评论抓取。查看[全部 6 个 Reddit 接口](https://feedmcp.com/zh/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [Reddit 帖子搜索](https://feedmcp.com/zh/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/reddit/posts/search` | $0.006 |
| [Reddit 版块的帖子](https://feedmcp.com/zh/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/reddit/subreddits/posts/list` | $0.006 |
| [Reddit 帖子详情](https://feedmcp.com/zh/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/reddit/posts/get` | $0.006 |
| [Reddit 帖子的评论](https://feedmcp.com/zh/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/reddit/posts/comments/list` | $0.006 |
| [Reddit 视频字幕](https://feedmcp.com/zh/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/reddit/posts/transcript/get` | $0.006 |

## 实现步骤

### 1. 导出带消费上限的 API Key

在[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)领 $0.10 试用额度（可调 16 次 $0.006 Reddit 接口），执行 `export FEEDMCP_API_KEY="fmk_live_…"`。

### 2. 全站搜索 + 扫描目标 Subreddit 的 rising/hot 帖子

调用 `/v1/reddit/posts/search` 按 `keyword` 与 `time="week"` 搜全站讨论，并用 `/v1/reddit/subreddits/posts/list`（`sort="rising"` 或 `"hot"`）盯紧垂直社区。

### 3. 抓取高互动帖子的一级评论做痛点归类

对筛选出的高回复帖子调用 `/v1/reddit/posts/comments/list`（$0.006/页），配合 `cursor` 翻页导出真实用户吐槽与需求。

## 完整代码示例

```python
import os, uuid, requests

API = "https://api.feedmcp.com"
HEADERS = {
    "Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}",
    "X-Max-Price": "0.006",
}

def rd_get(path: str, params: dict):
    r = requests.get(
        f"{API}{path}",
        params=params,
        headers={**HEADERS, "Idempotency-Key": str(uuid.uuid4())},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]

# 1. Sitewide Reddit keyword search ($0.006/call)
hits = rd_get("/v1/reddit/posts/search", {"keyword": "CRM pricing too expensive", "sort": "relevance", "time": "month"})["items"]

# 2. Rising posts in r/SaaS ($0.006/call)
rising = rd_get("/v1/reddit/subreddits/posts/list", {"id": "SaaS", "sort": "rising"})["items"]

# 3. Pull comments from the top 2 matching discussions ($0.006/call each)
for post in hits[:2]:
    comments = rd_get("/v1/reddit/posts/comments/list", {"url": post["url"]})["items"]
    print(f"[{post.get('subreddit')}] {post['title'][:65]} -> {len(comments)} comments")
```

> **更省代码的方式**：也可以直接安装官方零依赖 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）调用 `client.call()`、`client.paginate()` 与跨平台 `client.search_posts()`，或在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) / [GitHub 194 接口单页速查](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md) 中直接查阅和试调参数。

## 费用估算

按基础价计算，示例一轮约 **$0.024**。分页和备用线路会影响总价，实际费用见 meta.billing。

## 常见问题

### 跑完这份教程大概要花多少钱？

按基础价计算，示例一轮约 **$0.024**。分页和备用线路会影响总价，实际费用见 meta.billing。

### Reddit 评论接口返回几级评论？字幕接口支持无原生字幕的视频吗？

`/v1/reddit/posts/comments/list` 返回帖子下的一级评论（支持 `cursor` 翻页）；`/v1/reddit/posts/transcript/get` 提取 Reddit 视频原生字幕，若视频无可用字幕则不扣费（`charged: false`）。

### 没有代码基础，能在 AI 里直接完成同样的事吗？

可以。把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)装进 ChatGPT、Claude（支持 OAuth 免 Key 登录）、Cursor 或 Cherry Studio 后，用自然语言即可完成同样的查询与汇总。

## 更多指南

- [小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [抖音有 API 吗？用 Python 关键词搜视频、抓评论与查播放点赞（2026）](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [B 站有 API 吗？用 Python 搜视频、拉播放投币收藏与导出评论 CSV（2026）](https://feedmcp.com/zh/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [微博有 API 吗？用 Python 实时搜微博、抓评论与拉微博热搜榜（2026）](https://feedmcp.com/zh/guides/weibo-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [知乎有 API 吗？用 Python 搜问题回答、读回答全文与采集评论（2026）](https://feedmcp.com/zh/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [微信视频号有 API 吗？用 Python 定期跟踪账号作品、评论与直播回放（2026）](https://feedmcp.com/zh/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 Python 自动采集微信公众号历史文章、阅读点赞数与留言](https://feedmcp.com/zh/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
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
- [Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides
