---
title: "LinkedIn 公开数据与广告库 API Python 教程（2026）：免登录、免 Cookie 合规采集 | FeedMCP"
description: "免 LinkedIn 账号、免 Cookie、零封号风险：用 Python 读取公开公司主页、公司动态、公开帖子搜索与 LinkedIn 广告库素材（$0.006/次），支持商业 SaaS 与 AI Agent。"
canonical: "https://feedmcp.com/zh/guides/linkedin-public-data-ad-library-python/"
---
[技术指南](../guides.md)


# LinkedIn 公开数据与广告库 API Python 教程（2026）：免登录、免 Cookie 合规采集

在浏览器里挂个人 LinkedIn Cookie 抓数据极易触发封号。FeedMCP 只读取公开可见页面与公开广告库——**完全不需要 LinkedIn 登录、个人 Cookie 或无头浏览器**。本指南演示如何用 Python 以 $0.006/次抓取目标公司公开主页、近期动态以及 LinkedIn Ad Library 在投广告，适合 B2B 竞品情报与销售线索研究。详见[免登录公开数据合规说明](https://feedmcp.com/zh/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)与[全部 8 个 LinkedIn 接口](https://feedmcp.com/zh/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [LinkedIn 公司主页](https://feedmcp.com/zh/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/linkedin/companies/get` | $0.006 |
| [LinkedIn 公司发的帖子](https://feedmcp.com/zh/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/linkedin/companies/posts/list` | $0.006 |
| [LinkedIn 帖子搜索](https://feedmcp.com/zh/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/linkedin/posts/search` | $0.006 |
| [LinkedIn 广告搜索](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/linkedin/ads/search` | $0.006 |
| [LinkedIn 视频字幕](https://feedmcp.com/zh/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/linkedin/posts/transcript/get` | $0.006 |

## 实现步骤

### 1. 确认纯公开数据范围

只拉取公开公司主页、公开动态、公开帖子索引与 LinkedIn Ad Library，不涉及私信或需登录的个人联系方式（见[合规说明](https://feedmcp.com/zh/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)）。

### 2. 拉取目标公司主页与近期动态

依次调用 `/v1/linkedin/companies/get` 与 `/v1/linkedin/companies/posts/list`（各 $0.006/次）获取公司规模、简介与最新发帖。

### 3. 同步监控 LinkedIn 广告库在投素材

调用 `/v1/linkedin/ads/search`（$0.006/次）按 `company` 或 `keyword` 与 `country` 拉取竞品广告文案、标题、素材链接与出资方。

## 完整代码示例

```python
import os, uuid, requests

API = "https://api.feedmcp.com"
HEADERS = {
    "Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}",
    "X-Max-Price": "0.006",
}

def li_get(path: str, params: dict):
    r = requests.get(
        f"{API}{path}",
        params=params,
        headers={**HEADERS, "Idempotency-Key": str(uuid.uuid4())},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]

# 1. Public company profile & recent posts (no LinkedIn login or cookies)
company = li_get("/v1/linkedin/companies/get", {"id": "stripe"})["item"]
posts = li_get("/v1/linkedin/companies/posts/list", {"id": "stripe"})["items"]

# 2. Active creatives in the LinkedIn Ad Library ($0.006/call)
ads = li_get("/v1/linkedin/ads/search", {"company": "Stripe", "country": "US"})["items"]

# 3. Public LinkedIn posts mentioning a keyword ($0.006/call)
mentions = li_get("/v1/linkedin/posts/search", {"keyword": "usage-based billing", "time": "week"})["items"]

print(f"{company.get('name')}: {len(posts)} company posts | {len(ads)} active ads | {len(mentions)} keyword mentions")
```

> **更省代码的方式**：也可以直接安装官方零依赖 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）调用 `client.call()`、`client.paginate()` 与跨平台 `client.search_posts()`，或在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) / [GitHub 194 接口单页速查](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md) 中直接查阅和试调参数。

## 费用估算

按基础价计算，示例一轮约 **$0.024**。分页和备用线路会影响总价，实际费用见 meta.billing。

## 常见问题

### 跑完这份教程大概要花多少钱？

按基础价计算，示例一轮约 **$0.024**。分页和备用线路会影响总价，实际费用见 meta.billing。

### FeedMCP 需要我的 LinkedIn 账号、密码或 li_at Cookie 吗？

不需要。所有请求都在云端只读公开可见数据，不会接触你的个人或企业 LinkedIn 账号，零封号风险。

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
- [Reddit API Python 教程（2026）：按次自助关键词搜索、版块热帖与评论监控](https://feedmcp.com/zh/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides

---

> 在线文档：[https://feedmcp.com/zh/guides/linkedin-public-data-ad-library-python/](https://feedmcp.com/zh/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
