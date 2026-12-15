---
title: "抖音有 API 吗？用 Python 关键词搜视频、抓评论与查播放点赞（2026） | FeedMCP"
description: "免 Cookie、免 a_bogus 签名的 Python 抖音 API 完整教程：按关键词搜视频（$0.02）、查播放/点赞/收藏详情与作者资料、分页导出评论 CSV（$0.002/次），失败扣费 $0.00，注册送 $0.10 试用。"
canonical: "https://feedmcp.com/zh/guides/douyin-api-python/"
---
[技术指南](../guides.md)


# 抖音有 API 吗？用 Python 关键词搜视频、抓评论与查播放点赞（2026）

抖音开放平台的关键词视频搜索仅限企业品牌相关词且时间窗口受限，公开互动数据需作者授权；自建爬虫则频繁遭遇 Cookie 失效、`a_bogus` 签名更新与账号风控。下面用不到 55 行 Python 调用 FeedMCP 抖音 API，一次跑通**关键词搜视频（$0.02/次）→ 查视频播放/点赞/收藏详情（$0.002/次）→ 分页导出评论到 CSV（$0.002/页）→ 查作者资料（$0.002/次）**，无需抖音账号，失败不收费，注册即送 $0.10 试用额度。查看[全部 29 个抖音与星图接口](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)和[实时运行状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [抖音视频搜索](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/videos/search` | $0.02 |
| [抖音作品详情](https://feedmcp.com/zh/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/videos/get` | $0.002 |
| [抖音作品评论](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/videos/comments/list` | $0.002 |
| [抖音账号资料](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/users/get` | $0.002 |
| [抖音热榜](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/trends/list` | $0.002 |
| [星图达人报价](https://feedmcp.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/xingtu/creators/rates/get` | $0.04 |

## 实现步骤

### 1. 获取 API Key（注册送 $0.10，免绑卡）

在[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)用邮箱注册并建一把带花费上限的 API Key，执行 `export FEEDMCP_API_KEY="fmk_live_…"`。

### 2. 按关键词搜索抖音视频并拿到作品 ID

调用 `GET /v1/douyin/videos/search`（$0.02/次），传入 `keyword`、`sort`（`general`/`likes`/`latest`）与 `time` 筛选，返回作品列表、点赞、评论与收藏数。

### 3. 查询视频详情、作者资料并分页导出评论 CSV

按作品 ID 调用 `douyin.videos.get`（$0.002）补齐详情，`douyin.users.get`（$0.002）查作者粉丝资料，循环调用 `douyin.videos.comments.list`（$0.002/页）按 `page.next_cursor` 翻页写入 CSV。

## 完整代码示例

```python
import csv, os, uuid, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def search_videos(keyword: str, sort: str = "likes", time_range: str = "week"):
    r = requests.get(
        f"{API}/v1/douyin/videos/search",
        params={"keyword": keyword, "sort": sort, "time": time_range},
        headers={**AUTH, "X-Max-Price": "0.02"},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]["items"]

def get_video_and_author(video_id: str, author_id: str | None = None):
    detail = requests.get(
        f"{API}/v1/douyin/videos/get",
        params={"id": video_id},
        headers={**AUTH, "X-Max-Price": "0.002"},
        timeout=30,
    ).json()["data"]["item"]
    author = None
    if author_id:
        author = requests.get(
            f"{API}/v1/douyin/users/get",
            params={"id": author_id},
            headers={**AUTH, "X-Max-Price": "0.002"},
            timeout=30,
        ).json()["data"]["item"]
    return detail, author

def export_comments(video_id: str, max_pages: int = 3, out_csv: str = "douyin_comments.csv"):
    cursor, rows = None, []
    for _ in range(max_pages):
        params = {"id": video_id, "limit": 20, **({"cursor": cursor} if cursor else {})}
        headers = {**AUTH, "X-Max-Price": "0.002", "Idempotency-Key": str(uuid.uuid4())}
        body = requests.get(f"{API}/v1/douyin/videos/comments/list", params=params, headers=headers, timeout=30).json()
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
    videos = search_videos("户外露营帐篷", sort="likes", time_range="week")
    if videos:
        top = videos[0]
        detail, author = get_video_and_author(top["id"], (top.get("author") or {}).get("id"))
        print("Video:", detail["title"] or detail["text"][:40], "metrics:", detail["metrics"])
        if author:
            print("Author:", author["name"], "followers:", author.get("followers"))
        export_comments(top["id"], max_pages=3)
```

> **更省代码的方式**：也可以直接安装官方零依赖 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）调用 `client.call()`、`client.paginate()` 与跨平台 `client.search_posts()`，或在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) / [GitHub 193 接口单页速查](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md) 中直接查阅和试调参数。

## 费用估算

上述完整流程运行一次（1 次关键词搜索 `$0.02` + 1 次视频详情 `$0.002` + 1 次作者资料 `$0.002` + 3 页评论 `$0.006`）共 6 次调用，总计仅 **$0.03**；用新用户免绑卡送的 `$0.10` 试用额度可完整跑 3 轮，或单独拉取 50 页抖音评论/热榜。

## 抖音常见采集规模与预算表

| 采集任务 | 使用接口 | 预估调用数 | 预估费用 |
| --- | --- | --- | --- |
| 搜 1 个关键词 + 查首条视频/作者 + 导 3 页评论 | `videos.search` + `get` + `users.get` + `comments.list` | 6 次 | **$0.03**（免费额度可跑 3 轮） |
| 已知视频 ID 导出约 100 条一级评论 | `douyin.videos.comments.list`（$0.002/页，每页 20 条） | 5 页 | **$0.01** |
| 监控 10 个竞品抖音号最新作品列表 | `douyin.users.videos.list`（$0.002/次） | 10 次 | **$0.02** |
| 每天定时拉取抖音热搜榜（30 天） | `douyin.trends.list`（$0.002/次） | 30 次 | **$0.06 / 月** |
| 查达人星图刊例报价与粉丝画像 | `xingtu.creators.rates.get` + `followers.get` | 2 次 | **$0.044** |

需要排查爬虫签名问题或看星图达人批量筛选？查看 [抖音 a_bogus / msToken 替代方案](https://feedmcp.com/zh/answers/douyin-a-bogus-mstoken-sec-uid/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) 与 [抖音星图 + 小红书蒲公英达人筛选指南](https://feedmcp.com/zh/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 常见问题

### 跑完这份教程大概要花多少钱？

上述完整流程运行一次（1 次关键词搜索 `$0.02` + 1 次视频详情 `$0.002` + 1 次作者资料 `$0.002` + 3 页评论 `$0.006`）共 6 次调用，总计仅 **$0.03**；用新用户免绑卡送的 `$0.10` 试用额度可完整跑 3 轮，或单独拉取 50 页抖音评论/热榜。

### 替换开源抖音爬虫后，需要维护 Cookie、住宅代理或 a_bogus 签名吗？

不需要。所有签名、风控与请求调度都在 FeedMCP 服务端完成，你的 Python 脚本只需传 `Authorization: Bearer` 和业务参数；接口返回统一的 `post`/`comment`/`account` 结构，和 TikTok、小红书字段完全一致。

### 抖音评论和二级回复（楼中楼）都能按页导出吗？

可以。一级评论用 `douyin.videos.comments.list`（$0.002/页，返回 `reply_count`），有楼中楼回复时再调 `douyin.videos.comments.replies.list`（$0.002/页，传 `id` 和 `post_id`），空列表或失败不扣费。

### 需要查某视频的完整扩展统计字段怎么办？

在已核对接口上直接加 `view=full` 即可附带平台原始业务字段（`raw`），价格不变；同时支持用 `douyin.xingtu.videos.report.get`（$0.004）查询星图视频数据报告。

### 没有代码基础，能在 AI 里直接完成同样的事吗？

可以。把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)装进 ChatGPT、Claude（支持 OAuth 免 Key 登录）、Cursor 或 Cherry Studio 后，用自然语言即可完成同样的查询与汇总。

## 更多指南

- [小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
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
- [Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides
