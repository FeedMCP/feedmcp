---
title: "微信视频号有 API 吗？用 Python 定期跟踪账号作品、评论与直播回放（2026） | FeedMCP"
description: "免微信登录的 Python 微信视频号 API 教程：按名字找视频号（$0.03）、定期拉取账号作品列表与评论（$0.03/页）、读取二级回复（$0.025）与直播回放列表（$0.09），支持 REST 与 MCP。"
canonical: "https://feedmcp.com/zh/guides/wechat-channels-api-python/"
---
[技术指南](../guides.md)


# 微信视频号有 API 吗？用 Python 定期跟踪账号作品、评论与直播回放（2026）

微信视频号官方开放文档面向商家小店与自有视频号助手，没有跨账号读取任意公开视频号作品、评论和直播回放的接口。通过 FeedMCP 的 **7 个视频号公开接口**，用下面不到 55 行 Python 就能定期跟踪竞品或达人视频号：**找号（$0.03）→ 定时拉新作品（$0.03/页）→ 分页抓评论与回复（$0.03 / $0.025）→ 拉直播回放列表（$0.09/页）**，失败扣费 $0.00，注册送 $0.10 试用。查看[全部 7 个视频号接口](https://feedmcp.com/zh/apis/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)和[实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [微信账号搜索](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat/accounts/search` | $0.03（自动选择备用线路时 $0.05） |
| [视频号账号的作品](https://feedmcp.com/zh/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_channels/users/videos/list` | $0.03 |
| [视频号作品评论](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_channels/videos/comments/list` | $0.03 |
| [视频号评论的回复](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_channels/videos/comments/replies/list` | $0.025 |
| [视频号直播回放](https://feedmcp.com/zh/apis/wechat_channels/users/live_replays/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_channels/users/live_replays/list` | $0.09 |
| [视频号视频搜索](https://feedmcp.com/zh/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/wechat_channels/videos/search` | $0.03（自动选择备用线路时 $0.11） |

## 实现步骤

### 1. 定位目标视频号 ID（`v2_…@finder`）

调用 `GET /v1/wechat/accounts/search`（$0.03，传 `type=channels`）按名称找到视频号并拿到稳定的 `id`。

### 2. 定期拉取该视频号的最新作品列表与直播回放

定时任务调用 `wechat_channels.users.videos.list`（$0.03/页）拿最新作品 ID 和互动数；如需跟踪直播场次，调用 `wechat_channels.users.live_replays.list`（$0.09/页）获取标题、开播时间、时长与点赞/评论/转发/收藏数。

### 3. 按需对新作品分页抓取评论并导出 CSV

对有新增评论的作品调用 `wechat_channels.videos.comments.list`（$0.03/页），必要时用 `wechat_channels.videos.comments.replies.list`（$0.025/页）拉楼中楼回复。

## 完整代码示例

```python
import csv, os, uuid, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def find_channel_id(name: str) -> str:
    r = requests.get(
        f"{API}/v1/wechat/accounts/search",
        params={"keyword": name, "type": "channels"},
        headers={**AUTH, "X-Max-Price": "0.03"},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]["items"][0]["id"]

def fetch_channel_snapshot(channel_id: str):
    videos = requests.get(
        f"{API}/v1/wechat_channels/users/videos/list",
        params={"id": channel_id},
        headers={**AUTH, "X-Max-Price": "0.03"},
        timeout=30,
    ).json()["data"]["items"]
    replays = requests.get(
        f"{API}/v1/wechat_channels/users/live_replays/list",
        params={"id": channel_id},
        headers={**AUTH, "X-Max-Price": "0.09"},
        timeout=30,
    ).json()["data"]["items"]
    return videos, replays

def export_video_comments(video_id: str, max_pages: int = 2, out_csv: str = "channels_comments.csv"):
    cursor, rows = None, []
    for _ in range(max_pages):
        params = {"id": video_id, **({"cursor": cursor} if cursor else {})}
        headers = {**AUTH, "X-Max-Price": "0.03", "Idempotency-Key": str(uuid.uuid4())}
        body = requests.get(f"{API}/v1/wechat_channels/videos/comments/list", params=params, headers=headers, timeout=30).json()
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
    cid = find_channel_id("新能源评测")
    videos, replays = fetch_channel_snapshot(cid)
    print(f"Videos: {len(videos)}, Live replays: {len(replays)}")
    if videos:
        export_video_comments(videos[0]["id"], max_pages=1)
```

> **更省代码的方式**：也可以直接安装官方零依赖 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）调用 `client.call()`、`client.paginate()` 与跨平台 `client.search_posts()`，或在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) / [GitHub 194 接口单页速查](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md) 中直接查阅和试调参数。

## 费用估算

按基础价计算，示例一轮约 **$0.15**。分页和备用线路会影响总价，实际费用见 meta.billing。

## 定期跟踪视频号成本估算

| 跟踪频率与规模 | 涉及接口 | 单轮调用 | 单轮费用 |
| --- | --- | --- | --- |
| 跟踪 5 个视频号每日新作品（只拉作品列表） | `users.videos.list`（$0.03/页） | 5 次 | **$0.15 / 天** |
| 每周拉 5 个视频号直播回放 + 互动统计 | `users.live_replays.list`（$0.09/页） | 5 次 | **$0.45 / 周** |
| 按关键词全网搜视频号爆款视频 + 抓 2 页评论 | `videos.search` + `videos.comments.list` | 3 次 | **$0.09** |

## 常见问题

### 跑完这份教程大概要花多少钱？

按基础价计算，示例一轮约 **$0.15**。分页和备用线路会影响总价，实际费用见 meta.billing。

### 视频号直播回放接口能拿到哪些字段？

返回统一 `Post` 对象列表，包含回放标题、开播时间（`created_at`）、时长（`duration_seconds`）、封面，以及点赞、评论、转发和收藏等互动指标，支持游标翻页。

### 既能查作品评论，也能按关键词全网搜视频号视频吗？

可以。除了按账号查作品和回放，也可以调用 `wechat_channels.videos.search`（$0.03/次）按关键词、排序（相关性/最新/最热）、发布时间和时长筛选公开视频。

### 没有代码基础，能在 AI 里直接完成同样的事吗？

可以。把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)装进 ChatGPT、Claude（支持 OAuth 免 Key 登录）、Cursor 或 Cherry Studio 后，用自然语言即可完成同样的查询与汇总。

## 更多指南

- [小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [抖音有 API 吗？用 Python 关键词搜视频、抓评论与查播放点赞（2026）](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [B 站有 API 吗？用 Python 搜视频、拉播放投币收藏与导出评论 CSV（2026）](https://feedmcp.com/zh/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [微博有 API 吗？用 Python 实时搜微博、抓评论与拉微博热搜榜（2026）](https://feedmcp.com/zh/guides/weibo-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [知乎有 API 吗？用 Python 搜问题回答、读回答全文与采集评论（2026）](https://feedmcp.com/zh/guides/zhihu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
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

网页版: https://feedmcp.com/zh/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides

---

> 在线文档：[https://feedmcp.com/zh/guides/wechat-channels-api-python/](https://feedmcp.com/zh/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
