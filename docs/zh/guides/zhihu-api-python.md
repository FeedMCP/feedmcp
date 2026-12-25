---
title: "知乎有 API 吗？用 Python 搜问题回答、读回答全文与采集评论（2026） | FeedMCP"
description: "免登录的 Python 知乎 API 教程（全接口 $0.003/次）：按关键词搜索问题和回答、读取回答全文、分页采集评论及楼中楼回复、拉知乎热榜，注册送 $0.10 可调 33 次。"
canonical: "https://feedmcp.com/zh/guides/zhihu-api-python/"
---
[技术指南](../guides.md)


# 知乎有 API 吗？用 Python 搜问题回答、读回答全文与采集评论（2026）

知乎官方数据开放平台的全文与评论接口主要限于「我的创作」，无法按关键词批量获取公开回答全文和评论区讨论。使用 FeedMCP 的 **10 个知乎公开接口（全部统一 $0.003/次）**，下面不到 55 行 Python 就能跑通 **关键词搜问题与回答 → 读回答全文 → 分页导出评论 CSV**，注册免绑卡送 $0.10 试用额度（整整 33 次调用），失败扣费 $0.00。查看[全部 10 个知乎接口](https://feedmcp.com/zh/apis/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)和[实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [知乎内容搜索](https://feedmcp.com/zh/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/zhihu/posts/search` | $0.003 |
| [知乎回答详情](https://feedmcp.com/zh/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/zhihu/answers/get` | $0.003 |
| [知乎回答的评论](https://feedmcp.com/zh/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/zhihu/answers/comments/list` | $0.003 |
| [知乎问题下的回答](https://feedmcp.com/zh/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/zhihu/questions/answers/list` | $0.003 |
| [知乎热榜](https://feedmcp.com/zh/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/zhihu/trends/list` | $0.003 |

## 实现步骤

### 1. 导出 API Key（$0.10 试用金 = 33 次知乎调用）

在[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)注册并新建 API Key，执行 `export FEEDMCP_API_KEY="fmk_live_…"`。

### 2. 按关键词搜索知乎问题与回答

调用 `GET /v1/zhihu/posts/search`（$0.003）拿到匹配的回答或问题 ID；如果已有问题链接，可直接调 `zhihu.questions.answers.list`（$0.003）按默认或最新排序拉该问题下的全部高赞回答。

### 3. 读取回答全文并分页导出评论到 CSV

调用 `GET /v1/zhihu/answers/get`（$0.003，支持 `id` 或 `url`）获取干净的回答正文，再循环 `GET /v1/zhihu/answers/comments/list`（$0.003/页）把评论写入 CSV。

## 完整代码示例

```python
import csv, os, uuid, requests

API = "https://api.feedmcp.com"
HEADERS = {
    "Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}",
    "X-Max-Price": "0.003",
}

def search_zhihu(keyword: str):
    r = requests.get(f"{API}/v1/zhihu/posts/search", params={"keyword": keyword}, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r.json()["data"]["items"]

def get_answer_full(answer_id: str):
    r = requests.get(f"{API}/v1/zhihu/answers/get", params={"id": answer_id}, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r.json()["data"]["item"]

def export_answer_comments(answer_id: str, max_pages: int = 3, out_csv: str = "zhihu_comments.csv"):
    cursor, rows = None, []
    for _ in range(max_pages):
        params = {"id": answer_id, "limit": 20, **({"cursor": cursor} if cursor else {})}
        headers = {**HEADERS, "Idempotency-Key": str(uuid.uuid4())}
        body = requests.get(f"{API}/v1/zhihu/answers/comments/list", params=params, headers=headers, timeout=30).json()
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
    items = search_zhihu("洗地机测评")
    if items:
        ans = get_answer_full(items[0]["id"])
        print("Title:", ans.get("title"), "len:", len(ans.get("text") or ""), "likes:", (ans.get("metrics") or {}).get("likes"))
        export_answer_comments(ans["id"], max_pages=3)
```

> **更省代码的方式**：也可以直接安装官方零依赖 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）调用 `client.call()`、`client.paginate()` 与跨平台 `client.search_posts()`，或在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) / [GitHub 194 接口单页速查](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md) 中直接查阅和试调参数。

## 费用估算

按基础价计算，示例一轮约 **$0.015**。分页和备用线路会影响总价，实际费用见 meta.billing。

## 知乎批量采集费用参考

| 场景 | 使用接口 | 预估调用数 | 预估费用 |
| --- | --- | --- | --- |
| 关键词搜问题回答 + 10 篇回答全文 + 每篇 2 页评论 | `posts.search` + `answers.get` + `answers.comments.list` | 31 次 | **$0.093**（免费额度内） |
| 采集 1 个高热问题下前 5 页回答 | `zhihu.questions.answers.list`（$0.003/页） | 5 页 | **$0.015** |
| 每天定时获取知乎热榜（30 天） | `zhihu.trends.list`（$0.003/次） | 30 次 | **$0.09 / 月** |

查看免费知乎热榜每日归档：[知乎热榜存档](https://feedmcp.com/zh/tools/hot-search/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)，或阅读 [批量导出知乎回答与评论](https://feedmcp.com/zh/answers/export-zhihu-answers-and-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 常见问题

### 跑完这份教程大概要花多少钱？

按基础价计算，示例一轮约 **$0.015**。分页和备用线路会影响总价，实际费用见 meta.billing。

### 支持同时获取一级评论和评论区回复（楼中楼）吗？

支持。一级评论用 `zhihu.answers.comments.list`（$0.003/页），需要展开回复时调用 `zhihu.comments.replies.list`（$0.003/页）。

### 已知知乎问题链接，怎么直接拉下面所有回答？

直接把问题 ID 或完整 URL 传给 `GET /v1/zhihu/questions/answers/list`（$0.003/页），支持 `sort=default`（默认高赞）或 `sort=latest`（最新）。

### 没有代码基础，能在 AI 里直接完成同样的事吗？

可以。把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)装进 ChatGPT、Claude（支持 OAuth 免 Key 登录）、Cursor 或 Cherry Studio 后，用自然语言即可完成同样的查询与汇总。

## 更多指南

- [小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [抖音有 API 吗？用 Python 关键词搜视频、抓评论与查播放点赞（2026）](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [B 站有 API 吗？用 Python 搜视频、拉播放投币收藏与导出评论 CSV（2026）](https://feedmcp.com/zh/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [微博有 API 吗？用 Python 实时搜微博、抓评论与拉微博热搜榜（2026）](https://feedmcp.com/zh/guides/weibo-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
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
- [Reddit API Python 教程（2026）：按次自助关键词搜索、版块热帖与评论监控](https://feedmcp.com/zh/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides
