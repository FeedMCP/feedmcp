---
title: "YouTube API Python 教程（2026）：绕过 10,000 配额、提取视频字幕与楼中楼评论 | FeedMCP"
description: "无需 Google Cloud 配额审批：用 Python 调 FeedMCP YouTube API 搜索视频（$0.003）、批量提取带时间戳字幕（$0.006）并翻页抓评论与二级回复，失败不收费。"
canonical: "https://feedmcp.com/zh/guides/youtube-api-python-transcripts-comments/"
---
[技术指南](../guides.md)


# YouTube API Python 教程（2026）：绕过 10,000 配额、提取视频字幕与楼中楼评论

YouTube 官方 Data API 默认每天只有 10,000 单位配额，而一次 `search.list` 就要消耗 100 单位（每天最多搜 100 次），且不支持直接下载第三方视频字幕。本教程用不到 45 行 Python 通过 FeedMCP 调通 YouTube 关键词搜索（$0.003/次）、带时间戳字幕提取（$0.006/次）以及评论与嵌套回复翻页（$0.003/页）。查看[全部 8 个 YouTube 接口](https://feedmcp.com/zh/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)与[YouTube API 方案对比](https://feedmcp.com/zh/compare/youtube-data-api-alternatives/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [YouTube 视频搜索](https://feedmcp.com/zh/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/youtube/videos/search` | $0.003 |
| [YouTube 视频详情](https://feedmcp.com/zh/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/youtube/videos/get` | $0.003 |
| [YouTube 视频字幕](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/youtube/videos/transcript/get` | $0.006 |
| [YouTube 视频评论](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/youtube/videos/comments/list` | $0.003 |
| [YouTube 评论的回复](https://feedmcp.com/zh/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/youtube/videos/comments/replies/list` | $0.003 |

## 实现步骤

### 1. 设置 API Key 并开启单次限价

注册拿 $0.10 试用额度（可调 33 次 YouTube 搜索或评论），执行 `export FEEDMCP_API_KEY="fmk_live_…"`。

### 2. 按关键词与时间窗口搜视频

调用 `GET /v1/youtube/videos/search`（$0.003/次），传入 `keyword`、`time`、`country`、`language`，按播放量和互动筛选候选视频。

### 3. 拉取视频字幕与评论/二级回复

对高价值视频调用 `GET /v1/youtube/videos/transcript/get`（$0.006/次，无字幕自动不收费），再配合 `comments/list` 与 `comments/replies/list` 抓取观众真实提问与吐槽。

## 完整代码示例

```python
import os, uuid, requests

API = "https://api.feedmcp.com"
KEY = os.environ["FEEDMCP_API_KEY"]

def call_yt(path: str, params: dict, max_price: str):
    r = requests.get(
        f"{API}{path}",
        params=params,
        headers={
            "Authorization": f"Bearer {KEY}",
            "X-Max-Price": max_price,
            "Idempotency-Key": str(uuid.uuid4()),
        },
        timeout=30,
    )
    r.raise_for_status()
    return r.json()

# 1. Search YouTube videos ($0.003/call — no 100-unit quota burn)
videos = call_yt("/v1/youtube/videos/search", {
    "keyword": "mcp server tutorial",
    "time": "month",
    "country": "US",
    "language": "en",
}, max_price="0.003")["data"]["items"]

for v in videos[:3]:
    vid = v["id"]
    # 2. Extract timed public transcript ($0.006/call; $0.00 if no captions)
    tr = call_yt("/v1/youtube/videos/transcript/get", {"id": vid, "language": "en"}, max_price="0.006")
    text = (tr.get("data") or {}).get("item", {}).get("text", "")
    # 3. Fetch top comments ($0.003/call) and optional nested replies via reply token
    comments = call_yt("/v1/youtube/videos/comments/list", {"id": vid, "sort": "top"}, max_price="0.003")["data"]["items"]
    print(f"{v['title'][:60]} | transcript={len(text)} chars | comments={len(comments)}")
```

> **更省代码的方式**：也可以直接安装官方零依赖 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）调用 `client.call()`、`client.paginate()` 与跨平台 `client.search_posts()`，或在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) / [GitHub 194 接口单页速查](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md) 中直接查阅和试调参数。

## 费用估算

按基础价计算，示例一轮约 **$0.03**。分页和备用线路会影响总价，实际费用见 meta.billing。

## 常见问题

### 跑完这份教程大概要花多少钱？

按基础价计算，示例一轮约 **$0.03**。分页和备用线路会影响总价，实际费用见 meta.billing。

### 如果视频没有原生字幕，会扣费吗？

不会。`youtube.videos.transcript.get` 遇到无字幕、私密或已删除视频时返回 `charged: false`，扣费 $0.00。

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
- [LinkedIn 公开数据与广告库 API Python 教程（2026）：免登录、免 Cookie 合规采集](https://feedmcp.com/zh/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Reddit API Python 教程（2026）：按次自助关键词搜索、版块热帖与评论监控](https://feedmcp.com/zh/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides

---

> 在线文档：[https://feedmcp.com/zh/guides/youtube-api-python-transcripts-comments/](https://feedmcp.com/zh/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
