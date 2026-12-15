---
title: "电商选品怎么每天批量看抖音和小红书的关键词热度与爆款数据？（2026） | FeedMCP"
description: "用一把 API Key 每天自动拉取抖音巨量算数关键词每日指数、小红书蒲公英词热度与关联词，再追查双平台爆款笔记和视频的点赞、收藏、评论数据，附 Python 日报脚本与月度预算表。"
canonical: "https://feedmcp.com/zh/guides/douyin-xiaohongshu-keyword-heat-ecommerce/"
---
[技术指南](../guides.md)


# 电商选品怎么每天批量看抖音和小红书的关键词热度与爆款数据？（2026）

做电商选品和消费品投放，只靠人工翻千瓜、飞瓜网页看板很难把「多品类关键词逐日升温曲线 + 双平台爆款视频/笔记互动增量」自动汇总进自己的飞书表或 BI 系统。通过 FeedMCP，**一把 API Key 同时覆盖抖音巨量算数（每日指数 `$0.006`、关联词 `$0.002`、高指数低粉爆款视频 `$0.002`）和小红书蒲公英（关键词每日指数与关联词 `$0.04`、热榜笔记 `$0.04`、关键词搜笔记 `$0.04`）**，所有内容与互动字段完全统一，失败扣费 `$0.00`。查看[抖音 29 个接口](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)、[小红书 22 个接口](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)和[实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [巨量算数关键词指数](https://feedmcp.com/zh/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/index/keywords/history` | $0.006 |
| [巨量算数关联词](https://feedmcp.com/zh/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/index/keywords/related` | $0.002 |
| [巨量算数高指数视频](https://feedmcp.com/zh/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/index/videos/search` | $0.002 |
| [抖音视频搜索](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/videos/search` | $0.02 |
| [蒲公英关键词每日指数](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/xiaohongshu/pgy/keywords/history` | $0.04 |
| [蒲公英关键词关联词](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/xiaohongshu/pgy/keywords/related` | $0.04 |
| [小红书笔记搜索](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/xiaohongshu/notes/search` | $0.04 |
| [抖音热榜](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/trends/list` | $0.002 |

## 实现步骤

### 1. 配置一组品类种子词（如「防晒喷雾」「便携咖啡机」「无糖茶」）

把待观察的细分品类关键词放进脚本列表，并设置环境变量 `FEEDMCP_API_KEY`（新用户免费送 `$0.10`，线上 `$10` 起充无月费）。

### 2. 同时拉取抖音巨量算数与小红书蒲公英的每日搜索指数与关联词

抖音调 `douyin.index.keywords.history`（`$0.006`，可一次传多个词）和 `douyin.index.keywords.related`（`$0.002`）；小红书调 `xiaohongshu.pgy.keywords.history`（`$0.04`）和 `xiaohongshu.pgy.keywords.related`（`$0.04`），发现正在起量的新长尾需求。

### 3. 对升温关键词追查双平台爆款视频/笔记的点赞、收藏与评论数

抖音调 `douyin.index.videos.search`（`$0.002`，支持筛选 `low_fans_hit` 低粉爆款）或 `douyin.videos.search`（`$0.02`），小红书调 `xiaohongshu.notes.search`（`$0.04`，`sort=likes&time=week`），把双平台爆款导出到同一张选品表。

## 完整代码示例

```python
import csv, os, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def daily_keyword_report(keyword: str):
    # 1. 抖音巨量算数：每日热度指数 + 低粉爆款视频（$0.006 + $0.002）
    dy_hist = requests.get(
        f"{API}/v1/douyin/index/keywords/history",
        params={"keywords": keyword},
        headers={**AUTH, "X-Max-Price": "0.006"},
        timeout=30,
    ).json()["data"]
    dy_hits = requests.get(
        f"{API}/v1/douyin/index/videos/search",
        params={"keyword": keyword, "time": "7d", "type": "low_fans_hit", "limit": 10},
        headers={**AUTH, "X-Max-Price": "0.002"},
        timeout=30,
    ).json()["data"]["items"]

    # 2. 小红书蒲公英关键词每日指数 + 近 7 天高赞笔记（$0.04 + $0.04）
    xhs_hist = requests.get(
        f"{API}/v1/xiaohongshu/pgy/keywords/history",
        params={"keyword": keyword},
        headers={**AUTH, "X-Max-Price": "0.04"},
        timeout=30,
    ).json()["data"]
    xhs_hits = requests.get(
        f"{API}/v1/xiaohongshu/notes/search",
        params={"keyword": keyword, "sort": "likes", "time": "week"},
        headers={**AUTH, "X-Max-Price": "0.04"},
        timeout=30,
    ).json()["data"]["items"]

    # 3. 统一字段写入同一张双平台爆款选品 CSV
    with open(f"选品日报_{keyword}.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["platform", "id", "title", "author", "likes", "favorites", "comments", "url"])
        for item in [*dy_hits[:10], *xhs_hits[:10]]:
            m = item.get("metrics") or {}
            w.writerow([
                item["platform"], item["id"], item.get("title") or (item.get("text") or "")[:50],
                (item.get("author") or {}).get("name"), m.get("likes"), m.get("favorites"), m.get("comments"), item.get("url"),
            ])
    return dy_hist, xhs_hist, len(dy_hits), len(xhs_hits)

if __name__ == "__main__":
    _, _, dy_n, xhs_n = daily_keyword_report("敏感肌防晒")
    print(f"Exported {dy_n} Douyin + {xhs_n} Xiaohongshu viral posts")
```

> **更省代码的方式**：也可以直接安装官方零依赖 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）调用 `client.call()`、`client.paginate()` 与跨平台 `client.search_posts()`，或在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) / [GitHub 193 接口单页速查](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md) 中直接查阅和试调参数。

## 费用估算

单个品类词跑完「抖音巨量算数每日指数 `$0.006` + 抖音低粉爆款视频 `$0.002` + 小红书蒲公英指数 `$0.04` + 小红书近一周高赞笔记 `$0.04`」共 4 次调用，总计 **$0.088**，用新用户免费 `$0.10` 试用额度即可完整跑通 1 个词！每天追踪 5 个核心品类词，30 天月费仅约 **$13.2**（无固定 SaaS 年费）。

## 双平台电商选品监控月度成本参考

| 选品监控方案 | 涉及接口组合 | 单日费用 | 30 天预估 |
| --- | --- | --- | --- |
| 仅用抖音巨量算数盯 20 个词 + 低粉爆款视频 | `index.keywords.history` + `index.videos.search` | **$0.16 / 天** | **$4.8 / 月** |
| 5 个重点品类词每日双平台热度 + 爆款笔记/视频 | 巨量算数 + 蒲公英指数 + 双平台爆款搜索 | **$0.44 / 天** | **$13.2 / 月** |
| 每周补查 10 个飙升词的双平台关联长尾词 | `index.keywords.related` + `pgy.keywords.related` | **$0.42 / 周** | **$1.68 / 月** |

注意：抖音巨量算数与小红书蒲公英的指数口径各自独立，建议分别计算环比增速后再横向排品类优先级。想直接看每日免费热点榜单？访问 [今日全网热搜榜](https://feedmcp.com/zh/tools/hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 常见问题

### 跑完这份教程大概要花多少钱？

单个品类词跑完「抖音巨量算数每日指数 `$0.006` + 抖音低粉爆款视频 `$0.002` + 小红书蒲公英指数 `$0.04` + 小红书近一周高赞笔记 `$0.04`」共 4 次调用，总计 **$0.088**，用新用户免费 `$0.10` 试用额度即可完整跑通 1 个词！每天追踪 5 个核心品类词，30 天月费仅约 **$13.2**（无固定 SaaS 年费）。

### 可以直接筛选抖音「低粉爆款」和小红书「近期爆文」吗？

可以。抖音 `douyin.index.videos.search`（仅 $0.002/次）原生支持 `type=low_fans_hit`（低粉爆款）、`high_completion`（高完播）；小红书支持 `xiaohongshu.pgy.notes.trending`（内容广场热门笔记，$0.04）和 `xiaohongshu.notes.search`（按 `sort=likes` + `time=week` 筛选）。

### 抖音和小红书的返回字段一样吗？需要写两套解析器吗？

不需要。两个平台的内容接口都返回统一的 `Post` 对象（`id`、`title`、`text`、`author`、`metrics.likes/comments/favorites/shares`、`url`），直接合并进同一张选品表即可。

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
- [抖音星图 + 小红书蒲公英达人怎么放一张表筛选？粉丝、报价、互动率与粉丝画像 API（2026）](https://feedmcp.com/zh/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [消费品牌声量周报怎么用 API 自动生成？小红书、微博、公众号讨论量 + 微信指数（2026）](https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [YouTube API Python 教程（2026）：绕过 10,000 配额、提取视频字幕与楼中楼评论](https://feedmcp.com/zh/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [LinkedIn 公开数据与广告库 API Python 教程（2026）：免登录、免 Cookie 合规采集](https://feedmcp.com/zh/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Reddit API Python 教程（2026）：按次自助关键词搜索、版块热帖与评论监控](https://feedmcp.com/zh/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides

---

> 在线文档：[https://feedmcp.com/zh/guides/douyin-xiaohongshu-keyword-heat-ecommerce/](https://feedmcp.com/zh/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
