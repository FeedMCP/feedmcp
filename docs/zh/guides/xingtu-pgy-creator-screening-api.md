---
title: "抖音星图 + 小红书蒲公英达人怎么放一张表筛选？粉丝、报价、互动率与粉丝画像 API（2026） | FeedMCP"
description: "面向品牌与 MCN 达人投放系统：用一套统一 REST API 同时按品类关键词搜抖音星图和小红书蒲公英达人，拉取粉丝数、刊例报价、互动率指标与粉丝年龄/性别/地域画像，导出同一张筛选表。"
canonical: "https://feedmcp.com/zh/guides/xingtu-pgy-creator-screening-api/"
---
[技术指南](../guides.md)


# 抖音星图 + 小红书蒲公英达人怎么放一张表筛选？粉丝、报价、互动率与粉丝画像 API（2026）

美妆、个护、食品等消费品牌搭建自研达人筛选工具时，最大的痛点是抖音星图与小红书蒲公英各自封闭、字段完全不统一。FeedMCP 用**一把 Key、4 种统一商业对象（`Creator`、`Rate`、`Stats`、`Breakdown`）**同时覆盖 **12 个星图接口（`$0.003–$0.06`）和 15 个蒲公英接口（`$0.06`）**：按品类关键词找达人、对比粉丝数与各形式刊例报价、查互动率与阅读/完播表现、再拉取粉丝性别/年龄/地域/设备画像。查看[达人营销与报价接口全集](https://feedmcp.com/zh/roles/creators/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)和[实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [星图达人搜索](https://feedmcp.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/xingtu/creators/search` | $0.006 |
| [星图达人报价](https://feedmcp.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/xingtu/creators/rates/get` | $0.06 |
| [星图达人传播数据](https://feedmcp.com/zh/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/xingtu/creators/metrics` | $0.006（自动选择备用线路时 $0.15） |
| [星图达人粉丝画像](https://feedmcp.com/zh/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/xingtu/creators/followers/get` | $0.006 |
| [蒲公英博主搜索](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/xiaohongshu/pgy/creators/search` | $0.06 |
| [蒲公英博主数据概览](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/xiaohongshu/pgy/creators/metrics` | $0.06 |
| [蒲公英博主笔记表现](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/xiaohongshu/pgy/creators/performance` | $0.06 |
| [蒲公英博主粉丝画像](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/xiaohongshu/pgy/creators/followers/get` | $0.06 |

## 实现步骤

### 1. 按品类内容关键词同时搜索星图与蒲公英达人

抖音调 `douyin.xingtu.creators.search`（`$0.006`，传 `by=content` + 可选 `followers_min/followers_max`）；小红书调 `xiaohongshu.pgy.creators.search`（`$0.06`，传 `by=content`，每页 20 个博主，直接带粉丝数、图文/视频报价与互动中位数）。

### 2. 按达人 ID 补齐刊例报价与核心互动表现

抖音星图对候选达人调 `douyin.xingtu.creators.rates.get`（`$0.06`，拿到 1–20s / 21–60s / 60s+ 分档报价）和 `douyin.xingtu.creators.metrics`（`$0.006`，传播与互动率）；小红书蒲公英按需补调 `xiaohongshu.pgy.creators.performance`（`$0.06`，近 30/90 天笔记互动率与阅读中位数）。

### 3. 拉取双方粉丝画像并写入同一张达人筛选 CSV

分别调用 `douyin.xingtu.creators.followers.get`（`$0.006`）和 `xiaohongshu.pgy.creators.followers.get`（`$0.06`），拿到统一 `Breakdown` 结构的性别、年龄段、城市等级与 TGI 分布，直接过滤目标客群占比达标的达人。

## 完整代码示例

```python
import csv, os, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def screen_creators(keyword: str = "敏感肌防晒", top_n: int = 3):
    rows = []

    # 1. 抖音星图按内容关键词找达人（$0.006）
    xt_list = requests.get(
        f"{API}/v1/douyin/xingtu/creators/search",
        params={"keyword": keyword, "by": "content", "followers_min": 50000, "followers_max": 500000},
        headers={**AUTH, "X-Max-Price": "0.006"},
        timeout=30,
    ).json()["data"]["items"]

    for c in xt_list[:top_n]:
        cid = c["id"]
        rates = requests.get(f"{API}/v1/douyin/xingtu/creators/rates/get", params={"id": cid}, headers={**AUTH, "X-Max-Price": "0.06"}, timeout=30).json()["data"]
        metrics = requests.get(f"{API}/v1/douyin/xingtu/creators/metrics", params={"id": cid}, headers={**AUTH, "X-Max-Price": "0.006"}, timeout=30).json()["data"]
        audience = requests.get(f"{API}/v1/douyin/xingtu/creators/followers/get", params={"id": cid}, headers={**AUTH, "X-Max-Price": "0.006"}, timeout=30).json()["data"]
        rows.append({"platform": "douyin_xingtu", "id": cid, "name": c.get("name"), "followers": c.get("followers"), "rates": rates, "metrics": metrics, "audience": audience})

    # 2. 小红书蒲公英按内容关键词找博主（$0.06，搜索结果已含基础报价与互动中位数）
    pgy_list = requests.get(
        f"{API}/v1/xiaohongshu/pgy/creators/search",
        params={"keyword": keyword, "by": "content"},
        headers={**AUTH, "X-Max-Price": "0.06"},
        timeout=30,
    ).json()["data"]["items"]

    for c in pgy_list[:top_n]:
        cid = c["id"]
        perf = requests.get(f"{API}/v1/xiaohongshu/pgy/creators/performance", params={"id": cid}, headers={**AUTH, "X-Max-Price": "0.06"}, timeout=30).json()["data"]
        audience = requests.get(f"{API}/v1/xiaohongshu/pgy/creators/followers/get", params={"id": cid}, headers={**AUTH, "X-Max-Price": "0.06"}, timeout=30).json()["data"]
        rows.append({"platform": "xiaohongshu_pgy", "id": cid, "name": c.get("name"), "followers": c.get("followers"), "rates": c.get("rates"), "metrics": perf, "audience": audience})

    with open("达人双平台筛选表.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["platform", "id", "name", "followers", "rates", "metrics", "audience"])
        w.writeheader()
        w.writerows(rows)
    print(f"Exported {len(rows)} creators to 达人双平台筛选表.csv")

if __name__ == "__main__":
    screen_creators("敏感肌防晒", top_n=3)
```

> **更省代码的方式**：也可以直接安装官方零依赖 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）调用 `client.call()`、`client.paginate()` 与跨平台 `client.search_posts()`，或在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) / [GitHub 194 接口单页速查](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md) 中直接查阅和试调参数。

## 费用估算

按基础价计算，双平台各搜一页约 **$0.066**。分页和备用线路会影响总价，实际费用见 meta.billing。

## 达人建联筛选成本估算表

| 投放筛选阶段 | 调用接口 | 单次/单人费用 | 20 位达人总计 |
| --- | --- | --- | --- |
| 星图按关键词+粉丝区间搜 1 页候选 | `douyin.xingtu.creators.search` | **$0.006 / 页** | $0.006 |
| 星图逐个补报价 + 互动指标 + 粉丝画像 | `rates.get` + `metrics` + `followers.get` | **$0.072 / 人** | **$1.44**（20 人） |
| 蒲公英按关键词搜 1 页（20 位博主，自带报价） | `xiaohongshu.pgy.creators.search` | **$0.06 / 页** | $0.06 |
| 蒲公英逐个补笔记表现 + 粉丝画像 | `performance` + `followers.get` | **$0.12 / 人** | **$2.40**（20 人） |

提示：先通过搜索列表按粉丝数、报价区间粗筛，只对通过初筛的达人调报价与画像接口，可节省 70% 以上成本；跨平台对比互动率时建议在表格中分别标注抖音与小红书的统计口径。

## 常见问题

### 跑完这份教程大概要花多少钱？

按基础价计算，双平台各搜一页约 **$0.066**。分页和备用线路会影响总价，实际费用见 meta.billing。

### 如果我只有达人的普通抖音号 `sec_uid`，怎么查他的星图报价？

先调用 `douyin.xingtu.creators.lookup`（仅 $0.003）把普通抖音号转换成星图 ID，再调用 `rates.get`、`metrics` 和 `followers.get` 即可。

### 小红书蒲公英能查粉丝水军比例（粉丝质量）和过往商单笔记吗？

可以。除了基础画像，FeedMCP 还提供 `xiaohongshu.pgy.creators.followers.metrics`（粉丝质量/活跃度）、`followers.history`（涨粉趋势）与 `creators.notes.list`（历史笔记案例），均 `$0.06/次`。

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
- [消费品牌声量周报怎么用 API 自动生成？小红书、微博、公众号讨论量 + 微信指数（2026）](https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [YouTube API Python 教程（2026）：绕过 10,000 配额、提取视频字幕与楼中楼评论](https://feedmcp.com/zh/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [LinkedIn 公开数据与广告库 API Python 教程（2026）：免登录、免 Cookie 合规采集](https://feedmcp.com/zh/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Reddit API Python 教程（2026）：按次自助关键词搜索、版块热帖与评论监控](https://feedmcp.com/zh/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides

---

> 在线文档：[https://feedmcp.com/zh/guides/xingtu-pgy-creator-screening-api/](https://feedmcp.com/zh/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
