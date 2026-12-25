---
title: "消费品牌声量周报怎么用 API 自动生成？小红书、微博、公众号讨论量 + 微信指数（2026） | FeedMCP"
description: "面向消费投研与品牌公关团队：用一把 API Key 定期批量拉取多个品牌在小红书、微博、微信公众号的讨论帖子、评论口碑与微信指数历史曲线，附 Python 周报脚本与成本表。"
canonical: "https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/"
---
[技术指南](../guides.md)


# 消费品牌声量周报怎么用 API 自动生成？小红书、微博、公众号讨论量 + 微信指数（2026）

券商消费研究团队和品牌市场部做竞品声量跟踪时，往往要同时拼四块数据：**小红书种草与口碑评论、微博实时讨论量、微信公众号行业文章与阅读数、以及微信指数 90 天热度序列**。FeedMCP 用一把 API Key 和统一字段打通这四个数据源，无需采购多套高价年费系统，按周定时拉取、失败扣费 `$0.00`。查看[微信指数接口](https://feedmcp.com/zh/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)、[社媒舆情 API](https://feedmcp.com/zh/social-listening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)和[实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [微信指数](https://feedmcp.com/zh/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat/index/history` | $0.22 |
| [小红书笔记搜索](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/xiaohongshu/notes/search` | $0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12） |
| [小红书笔记评论](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/xiaohongshu/notes/comments/list` | $0.03（自动选择备用线路时 $0.07 / $0.10） |
| [微博实时搜索](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/weibo/posts/search` | $0.003 |
| [微博评论](https://feedmcp.com/zh/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/weibo/posts/comments/list` | $0.003 |
| [公众号文章搜索](https://feedmcp.com/zh/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_mp/articles/search` | $0.03（自动选择备用线路时 $0.11） |
| [公众号文章阅读数和互动](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_mp/articles/stats` | $0.03（自动选择备用线路时 $0.05） |
| [公众号文章留言](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_mp/articles/comments/list` | $0.03 |

## 实现步骤

### 1. 维护品牌词表与固定统计口径

列出要对比的 3–10 个消费品牌名（及常见简称），在脚本里固定每周拉取的时间窗口与排序方式，确保时间序列前后可比。

### 2. 批量拉取三平台讨论帖与评论口碑原始语料

小红书调 `xiaohongshu.notes.search`（`$0.04`，`time=week`）、微博调 `weibo.posts.search`（`$0.003`）、公众号调 `wechat_mp.articles.search`（`$0.03`，`time=week`）；再对高互动内容拉评论供大模型做正负面情感打标，公众号高热文章可补调 `wechat_mp.articles.stats`（`$0.03`）查阅读点赞。

### 3. 补齐微信指数历史趋势序列并输出周报 JSON/CSV

对每个品牌词调用 `GET /v1/wechat/index/history`（`$0.22`），将微信指数作为独立的热度序列保留（不与讨论条数直接相加），输出品牌声量周报底表。

## 完整代码示例

```python
import json, os, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def track_brand_week(brand: str):
    xhs = requests.get(
        f"{API}/v1/xiaohongshu/notes/search",
        params={"keyword": brand, "sort": "latest", "time": "week"},
        headers={**AUTH, "X-Max-Price": "0.04"},
        timeout=30,
    ).json()["data"]["items"]

    wb = requests.get(
        f"{API}/v1/weibo/posts/search",
        params={"keyword": brand},
        headers={**AUTH, "X-Max-Price": "0.003"},
        timeout=30,
    ).json()["data"]["items"]

    mp = requests.get(
        f"{API}/v1/wechat_mp/articles/search",
        params={"keyword": brand, "sort": "latest", "time": "week"},
        headers={**AUTH, "X-Max-Price": "0.03"},
        timeout=30,
    ).json()["data"]["items"]

    wx_index = requests.get(
        f"{API}/v1/wechat/index/history",
        params={"keyword": brand},
        headers={**AUTH, "X-Max-Price": "0.22"},
        timeout=30,
    ).json()["data"]

    # 对小红书首篇高互动笔记顺手抓 1 页评论做口碑抽样（$0.03）
    sample_comments = []
    if xhs:
        c_res = requests.get(
            f"{API}/v1/xiaohongshu/notes/comments/list",
            params={"id": xhs[0]["id"]},
            headers={**AUTH, "X-Max-Price": "0.03"},
            timeout=30,
        ).json()
        sample_comments = (c_res.get("data") or {}).get("items") or []

    return {
        "brand": brand,
        "weekly_sample_counts": {"xiaohongshu": len(xhs), "weibo": len(wb), "wechat_mp": len(mp)},
        "wechat_index": wx_index,
        "sample_comments_count": len(sample_comments),
    }

if __name__ == "__main__":
    report = [track_brand_week(b) for b in ["霸王茶姬", "喜茶"]]
    with open("brand_weekly_sov.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print("Saved brand_weekly_sov.json")
```

> **更省代码的方式**：也可以直接安装官方零依赖 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）调用 `client.call()`、`client.paginate()` 与跨平台 `client.search_posts()`，或在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) / [GitHub 194 接口单页速查](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md) 中直接查阅和试调参数。

## 费用估算

按基础价计算，示例一轮约 **$0.323**。分页和备用线路会影响总价，实际费用见 meta.billing。

## 消费投研周报成本估算

| 跟踪规模 | 单品牌周度接口组合 | 单周费用 | 月度预估（4 周） |
| --- | --- | --- | --- |
| 跟踪 5 个消费品牌基础声量 + 微信指数 | 三平台搜索 + 微信指数 | **$1.465 / 周** | **$5.86 / 月** |
| 跟踪 5 个品牌 + 每品牌抓 5 条高热帖评论做情感打标 | 三平台搜索 + 微信指数 + 评论抽样 | **$2.215 / 周** | **$8.86 / 月** |
| 跟踪 10 个竞品品牌 + 公众号爆文阅读数统计 | 三平台搜索 + 微信指数 + `articles.stats` | **$4.43 / 周** | **$17.72 / 月** |

研究方法提示：微信指数是微信内部综合热度分值，不能与小红书/微博的去重帖子数直接相加；建议周报中将「各平台去重讨论量」「评论正负面占比」与「微信指数环比变化」分列呈现。需要结合实时告警？查看 [社媒舆情 API](https://feedmcp.com/zh/social-listening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 常见问题

### 跑完这份教程大概要花多少钱？

按基础价计算，示例一轮约 **$0.323**。分页和备用线路会影响总价，实际费用见 meta.billing。

### 微信指数接口一次返回多久的历史趋势？

`wechat.index.history`（$0.22/次）返回该关键词近期每日微信指数历史序列；如需扩展品牌关联热词，还可调用 `wechat.keywords.related`（$0.22/次）。

### 怎么自动判断这些评论是正面、中性还是负面？

FeedMCP 返回结构干净、无冗余 HTML 的统一 `Comment` 列表，可直接喂给你们自己的大模型做情绪打标与归因，或直接用 Claude / ChatGPT 接入 FeedMCP MCP 一句话产出品牌口碑周报。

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
- [YouTube API Python 教程（2026）：绕过 10,000 配额、提取视频字幕与楼中楼评论](https://feedmcp.com/zh/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [LinkedIn 公开数据与广告库 API Python 教程（2026）：免登录、免 Cookie 合规采集](https://feedmcp.com/zh/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Reddit API Python 教程（2026）：按次自助关键词搜索、版块热帖与评论监控](https://feedmcp.com/zh/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides

---

> 在线文档：[https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/](https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
