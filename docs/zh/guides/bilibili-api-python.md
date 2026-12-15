---
title: "B 站有 API 吗？用 Python 搜视频、拉播放投币收藏与导出评论 CSV（2026） | FeedMCP"
description: "免 WBI 签名、免 412 风控的 Python B 站 API 教程：按关键词搜视频（$0.003）、按 BV 号查播放/投币/收藏/弹幕详情与分页导出评论 CSV（$0.002/次），注册送 $0.10 试用。"
canonical: "https://feedmcp.com/zh/guides/bilibili-api-python/"
---
[技术指南](../guides.md)


# B 站有 API 吗？用 Python 搜视频、拉播放投币收藏与导出评论 CSV（2026）

哔哩哔哩开放平台文档主要面向授权账号和自家稿件，不提供按关键词批量搜索全站视频与任意评论的公共接口；直接抓 Web 接口则很快遇到 WBI 签名变动、`-412` / `-352` 频率拦截。下面用不到 55 行 Python 调用 FeedMCP B 站 API，一步串联 **关键词搜索拿 BV 号（$0.003）→ 查视频详情拿播放/投币/收藏/点赞/弹幕（$0.002）→ 分页导出评论到 CSV（$0.002/页）**，注册免绑卡送 $0.10 试用额度，失败扣费 $0.00。查看[全部 8 个 B 站接口](https://feedmcp.com/zh/apis/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)和[实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [B 站视频搜索](https://feedmcp.com/zh/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/bilibili/videos/search` | $0.003 |
| [B 站视频详情](https://feedmcp.com/zh/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/bilibili/videos/get` | $0.002 |
| [B 站视频评论](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/bilibili/videos/comments/list` | $0.002 |
| [B 站评论的回复](https://feedmcp.com/zh/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/bilibili/videos/comments/replies/list` | $0.002 |
| [B 站热搜](https://feedmcp.com/zh/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/bilibili/trends/list` | $0.002 |

## 实现步骤

### 1. 导出 API Key（注册送 $0.10，可跑 30+ 次搜评流程）

在[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)注册并创建 API Key，执行 `export FEEDMCP_API_KEY="fmk_live_…"`。

### 2. 按关键词搜索 B 站视频拿到 BV 号

调用 `GET /v1/bilibili/videos/search`（$0.003/次），传入 `keyword` 与 `sort`（`general`/`plays`/`latest`），返回匹配视频的 BV 号和基础播放数据。

### 3. 查视频播放/投币/收藏数并分页导出评论 CSV

对目标 BV 号调用 `bilibili.videos.get`（$0.002），直接从标准字段 `metrics` 里拿到 `views`（播放）、`coins`（投币）、`favorites`（收藏）、`likes`（点赞）、`danmaku`（弹幕），再循环 `bilibili.videos.comments.list`（$0.002/页）导出评论到 CSV。

## 完整代码示例

```python
import csv, os, uuid, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def search_bili(keyword: str, sort: str = "plays"):
    r = requests.get(
        f"{API}/v1/bilibili/videos/search",
        params={"keyword": keyword, "sort": sort},
        headers={**AUTH, "X-Max-Price": "0.003"},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]["items"]

def get_video_stats(bvid: str):
    r = requests.get(
        f"{API}/v1/bilibili/videos/get",
        params={"id": bvid},
        headers={**AUTH, "X-Max-Price": "0.002"},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]["item"]

def export_comments(bvid: str, max_pages: int = 3, out_csv: str = "bilibili_comments.csv"):
    cursor, rows = None, []
    for _ in range(max_pages):
        params = {"id": bvid, **({"cursor": cursor} if cursor else {})}
        headers = {**AUTH, "X-Max-Price": "0.002", "Idempotency-Key": str(uuid.uuid4())}
        body = requests.get(f"{API}/v1/bilibili/videos/comments/list", params=params, headers=headers, timeout=30).json()
        if body.get("code") != "ok":
            break
        rows.extend(body["data"]["items"])
        cursor = (body.get("page") or {}).get("next_cursor")
        if not cursor:
            break
    with open(out_csv, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["id", "author", "likes", "reply_count", "created_at", "text"])
        for c in rows:
            w.writerow([c["id"], (c.get("author") or {}).get("name"), c.get("likes"), c.get("reply_count"), c.get("created_at"), c.get("text")])
    print(f"Saved {len(rows)} comments to {out_csv}")

if __name__ == "__main__":
    videos = search_bili("降噪耳机评测", sort="plays")
    if videos:
        bvid = videos[0]["id"]
        v = get_video_stats(bvid)
        m = v["metrics"]
        print(f"{bvid} | {v['title']} | 播放={m['views']} 投币={m['coins']} 收藏={m['favorites']} 点赞={m['likes']}")
        export_comments(bvid, max_pages=3)
```

> **更省代码的方式**：也可以直接安装官方零依赖 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）调用 `client.call()`、`client.paginate()` 与跨平台 `client.search_posts()`，或在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) / [GitHub 193 接口单页速查](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md) 中直接查阅和试调参数。

## 费用估算

上述脚本运行一次（1 次搜索 `$0.003` + 1 次详情 `$0.002` + 3 页评论 `$0.006`）共 5 次调用，总计仅 **$0.011**；新用户注册免绑卡送的 `$0.10` 试用额度可完整跑 **9 轮**，或单独查 50 条视频的播放/投币/收藏数。

## B 站采集费用速算

| 采集任务 | 使用接口 | 预估调用数 | 预估费用 |
| --- | --- | --- | --- |
| 关键词搜 1 批视频 + 首条播放/投币/收藏 + 3 页评论 | `videos.search` + `get` + `comments.list` | 5 次 | **$0.011**（免费额度可跑 9 轮） |
| 批量拉 50 条 BV 视频的播放、投币、收藏、弹幕 | `bilibili.videos.get`（$0.002/条） | 50 次 | **$0.10** |
| 导出单条视频 10 页评论（含高赞讨论） | `bilibili.videos.comments.list`（$0.002/页） | 10 页 | **$0.02** |
| 每天定时汇总 B 站热搜榜（30 天） | `bilibili.trends.list`（$0.002/次） | 30 次 | **$0.06 / 月** |

遇到自建爬虫 `-412` / `-352` 报错？查看 [B 站 412 / 352 解决方案](https://feedmcp.com/zh/answers/bilibili-error-412-and-352/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) 和 [导出 B 站评论说明](https://feedmcp.com/zh/answers/export-bilibili-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 常见问题

### 跑完这份教程大概要花多少钱？

上述脚本运行一次（1 次搜索 `$0.003` + 1 次详情 `$0.002` + 3 页评论 `$0.006`）共 5 次调用，总计仅 **$0.011**；新用户注册免绑卡送的 `$0.10` 试用额度可完整跑 **9 轮**，或单独查 50 条视频的播放/投币/收藏数。

### `bilibili.videos.get` 需要传 `view=full` 才能拿到投币数和收藏数吗？

不需要。FeedMCP 在标准返回对象 `data.item.metrics` 里已经直接清洗好了 `views`（播放）、`coins`（投币）、`favorites`（收藏）、`likes`（点赞）、`comments`（评论）、`shares`（分享）和 `danmaku`（弹幕）。

### 支持拉取 B 站评论的楼中楼回复吗？

支持。对有回复的评论调用 `GET /v1/bilibili/videos/comments/replies/list`（$0.002/页），传入评论 `id` 与视频 `post_id`（BV 号）即可分页拉取全部二级回复。

### 不需要 B 站 Cookie 或 SESSDATA 吗？

不需要。所有接口只读取公开视频与评论，免登录、免 WBI 签名，失败调用扣费 $0.00。

### 没有代码基础，能在 AI 里直接完成同样的事吗？

可以。把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)装进 ChatGPT、Claude（支持 OAuth 免 Key 登录）、Cursor 或 Cherry Studio 后，用自然语言即可完成同样的查询与汇总。

## 更多指南

- [小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [抖音有 API 吗？用 Python 关键词搜视频、抓评论与查播放点赞（2026）](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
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
- [Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides
