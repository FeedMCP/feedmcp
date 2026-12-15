---
title: "Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价 | FeedMCP"
description: "免创作者 OAuth 与学术限制：用 Python 搜索公开 Instagram Reels、TikTok 地区视频与 TikTok Shop 商品评价，自动提取 2 分钟内 AI 语音转写（$0.002–$0.006/次）。"
canonical: "https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/"
---
[技术指南](../guides.md)


# Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价

欧美 DTC 品牌、跨境电商和创意团队拆解爆款脚本时，官方 Instagram Graph API 要求拿到对方创作者 OAuth 授权，而 TikTok Research API 禁止商业用途。本指南用一套 Python 脚本同时打通 **Instagram 公开 Reels 搜索与 AI 语音转写**、**TikTok 地区爆款视频与字幕**以及 **TikTok Shop 商品搜索与真实买家评价**，全部免登录、支持商业使用。查看 [Instagram 公开数据对比](https://feedmcp.com/zh/compare/instagram-public-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)与 [TikTok 商业数据对比](https://feedmcp.com/zh/compare/tiktok-commercial-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [Instagram Reels 搜索](https://feedmcp.com/zh/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/instagram/reels/search` | $0.003 |
| [Instagram 视频字幕](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/instagram/posts/transcript/get` | $0.006 |
| [Instagram 帖子评论](https://feedmcp.com/zh/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/instagram/posts/comments/list` | $0.003 |
| [TikTok 视频搜索](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/tiktok/videos/search` | $0.002 |
| [TikTok 视频字幕](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/tiktok/videos/transcript/get` | $0.006 |
| [TikTok Shop 商品搜索](https://feedmcp.com/zh/apis/tiktok/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/tiktok/shop/products/search` | $0.004 |
| [TikTok Shop 商品评价](https://feedmcp.com/zh/apis/tiktok/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/tiktok/shop/products/reviews/list` | $0.004 |

## 实现步骤

### 1. 分别搜索 Instagram Reels 与 TikTok 地区热门视频

调用 `/v1/instagram/reels/search`（$0.003/次）与 `/v1/tiktok/videos/search`（$0.002/次，带 `region="US"`），按互动数选出 Top 2–3 条高转化短视频。

### 2. 自动提取口播脚本（含 2 分钟内无字幕 AI 转写）

调用 `/v1/instagram/posts/transcript/get` 与 `/v1/tiktok/videos/transcript/get`（$0.006/次），无原生字幕时自动为 2 分钟内短视频生成 AI 转写，直接拿前 3 秒钩子文案。

### 3. 交叉核验 TikTok Shop 同类商品与买家差评

调用 `/v1/tiktok/shop/products/search` 与 `/v1/tiktok/shop/products/reviews/list`（$0.004/次），把真实买家差评痛点直接改写成下一条广告脚本开场钩子。

## 完整代码示例

```python
import os, uuid, requests

API = "https://api.feedmcp.com"
KEY = os.environ["FEEDMCP_API_KEY"]

def fetch(path: str, params: dict, max_price: str):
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
    return r.json()["data"]

# 1. Search public Instagram Reels ($0.003) & transcribe top Reel ($0.006, AI fallback <= 2 min)
reels = fetch("/v1/instagram/reels/search", {"keyword": "led face mask"}, max_price="0.003")["items"]
if reels:
    reel_script = fetch("/v1/instagram/posts/transcript/get", {"url": reels[0]["url"]}, max_price="0.006")["item"]
    print("Top Reel hook:", (reel_script.get("text") or "")[:140])

# 2. Search US TikTok videos ($0.002) & transcribe top video ($0.006)
tt_videos = fetch("/v1/tiktok/videos/search", {"keyword": "led face mask", "region": "US", "time": "month"}, max_price="0.002")["items"]
if tt_videos:
    tt_script = fetch("/v1/tiktok/videos/transcript/get", {"url": tt_videos[0]["url"]}, max_price="0.006")["item"]
    print("Top TikTok hook:", (tt_script.get("text") or "")[:140])

# 3. Search TikTok Shop products ($0.004) & pull verified buyer reviews ($0.004)
products = fetch("/v1/tiktok/shop/products/search", {"keyword": "led face mask", "country": "US"}, max_price="0.004")["items"]
if products:
    reviews = fetch("/v1/tiktok/shop/products/reviews/list", {"id": products[0]["id"], "country": "US"}, max_price="0.004")["items"]
    print(f"TikTok Shop '{products[0].get('title', '')[:45]}': {len(reviews)} buyer reviews fetched")
```

> **更省代码的方式**：也可以直接安装官方零依赖 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）调用 `client.call()`、`client.paginate()` 与跨平台 `client.search_posts()`，或在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) / [GitHub 193 接口单页速查](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md) 中直接查阅和试调参数。

## 费用估算

1 次 IG Reels 搜索（$0.003）+ 1 条 Reels 转写（$0.006）+ 1 次 TikTok 搜索（$0.002）+ 1 条 TikTok 转写（$0.006）+ 1 次 TikTok Shop 搜品与 1 页评价（$0.008）= **$0.025 / 品类**。

## 常见问题

### 跑完这份教程大概要花多少钱？

1 次 IG Reels 搜索（$0.003）+ 1 条 Reels 转写（$0.006）+ 1 次 TikTok 搜索（$0.002）+ 1 条 TikTok 转写（$0.006）+ 1 次 TikTok Shop 搜品与 1 页评价（$0.008）= **$0.025 / 品类**。

### 需要被调研达人授权 Instagram Graph API 吗？

不需要。FeedMCP 只读公开账号、公开 Reels、话题帖子与评论回复，不需要目标创作者的 OAuth 授权。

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
- [X（Twitter）按条计费省钱指南：如何以 $0.0003/条 搭建低成本监控流](https://feedmcp.com/zh/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [生产级 AI Agent 防花超指南：Key 上限、X-Max-Price 与 Idempotency-Key](https://feedmcp.com/zh/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [电商选品怎么每天批量看抖音和小红书的关键词热度与爆款数据？（2026）](https://feedmcp.com/zh/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [抖音星图 + 小红书蒲公英达人怎么放一张表筛选？粉丝、报价、互动率与粉丝画像 API（2026）](https://feedmcp.com/zh/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [消费品牌声量周报怎么用 API 自动生成？小红书、微博、公众号讨论量 + 微信指数（2026）](https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [YouTube API Python 教程（2026）：绕过 10,000 配额、提取视频字幕与楼中楼评论](https://feedmcp.com/zh/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [LinkedIn 公开数据与广告库 API Python 教程（2026）：免登录、免 Cookie 合规采集](https://feedmcp.com/zh/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Reddit API Python 教程（2026）：按次自助关键词搜索、版块热帖与评论监控](https://feedmcp.com/zh/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides

---

> 在线文档：[https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
