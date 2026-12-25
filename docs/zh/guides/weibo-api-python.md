---
title: "微博有 API 吗？用 Python 实时搜微博、抓评论与拉微博热搜榜（2026） | FeedMCP"
description: "免微博账号与 Cookie 的 Python 微博 API 完整脚本：按关键词实时搜微博（$0.003）、分页抓取评论与二级回复（$0.003）、拉取微博实时热搜榜前 50（$0.003），注册送 $0.10。"
canonical: "https://feedmcp.com/zh/guides/weibo-api-python/"
---
[技术指南](../guides.md)


# 微博有 API 吗？用 Python 实时搜微博、抓评论与拉微博热搜榜（2026）

微博开放平台的实时关键词搜索和全量评论接口通常需要企业商业授权或受限于体验额度，自建 Cookie 爬虫又极易掉登录。用下面不到 55 行 Python 调用 FeedMCP 微博 API，**一条脚本搞定关键词实时搜微博（$0.003/次）、按帖分页抓评论与楼中楼（$0.003/页）、以及拉取微博热搜主榜与分类榜（$0.003/次）**，注册送 $0.10 试用额度，失败扣费 $0.00。查看[全部 8 个微博接口](https://feedmcp.com/zh/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)和[实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [微博实时搜索](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/weibo/posts/search` | $0.003 |
| [微博评论](https://feedmcp.com/zh/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/weibo/posts/comments/list` | $0.003 |
| [微博评论的回复](https://feedmcp.com/zh/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/weibo/comments/replies/list` | $0.003 |
| [微博热搜榜](https://feedmcp.com/zh/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/weibo/trends/list` | $0.003 |
| [单条微博](https://feedmcp.com/zh/apis/weibo/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/weibo/posts/get` | $0.003 |

## 实现步骤

### 1. 导出 API Key（注册送 $0.10，可调 30–33 次）

在[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)注册拿免费试用额度并创建 API Key，执行 `export FEEDMCP_API_KEY="fmk_live_…"`。

### 2. 拉取微博实时热搜榜与关键词实时搜索

调用 `GET /v1/weibo/trends/list`（$0.003，支持 `category=realtime/social/entertainment/tech`）拿热搜前 50，再用 `GET /v1/weibo/posts/search`（$0.003）按关键词搜最新微博。

### 3. 对有评论的微博分页拉取评论导出 CSV

建议先判断帖子 `metrics.comments > 0`，再调用 `GET /v1/weibo/posts/comments/list`（$0.003/页）按 `page.next_cursor` 翻页并导出 CSV。

## 完整代码示例

```python
import csv, os, uuid, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def get_hot_search(category: str = "realtime"):
    r = requests.get(
        f"{API}/v1/weibo/trends/list",
        params={"category": category},
        headers={**AUTH, "X-Max-Price": "0.003"},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]["items"]

def search_weibo(keyword: str):
    r = requests.get(
        f"{API}/v1/weibo/posts/search",
        params={"keyword": keyword},
        headers={**AUTH, "X-Max-Price": "0.003"},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]["items"]

def export_comments(post_id: str, max_pages: int = 3, out_csv: str = "weibo_comments.csv"):
    cursor, rows = None, []
    for _ in range(max_pages):
        params = {"id": post_id, "limit": 20, **({"cursor": cursor} if cursor else {})}
        headers = {**AUTH, "X-Max-Price": "0.003", "Idempotency-Key": str(uuid.uuid4())}
        body = requests.get(f"{API}/v1/weibo/posts/comments/list", params=params, headers=headers, timeout=30).json()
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
    trends = get_hot_search("realtime")
    print("Top 3 Weibo Hot:", [t["title"] for t in trends[:3]])
    posts = search_weibo("新能源汽车")
    target = next((p for p in posts if (p.get("metrics") or {}).get("comments", 0) > 0), None)
    if target:
        export_comments(target["id"], max_pages=3)
```

> **更省代码的方式**：也可以直接安装官方零依赖 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）调用 `client.call()`、`client.paginate()` 与跨平台 `client.search_posts()`，或在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) / [GitHub 194 接口单页速查](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md) 中直接查阅和试调参数。

## 费用估算

按基础价计算，示例一轮约 **$0.015**。分页和备用线路会影响总价，实际费用见 meta.billing。

## 微博实时舆情监测预算示例

| 任务 | 使用接口 | 预估调用数 | 预估费用 |
| --- | --- | --- | --- |
| 每小时拉 1 次微博热搜主榜（全天 24 次） | `weibo.trends.list`（$0.003/次） | 24 次/天 | **$0.072 / 天** |
| 10 个品牌关键词各搜 1 次 + 20 篇高互动帖评论 | `posts.search` ($0.003) + `comments.list` ($0.003) | 30 次 | **$0.09** |
| 拉取某热点微博下 200 条一级评论 | `weibo.posts.comments.list`（每页 20 条） | 10 页 | **$0.03** |

需要免费在线看微博热搜历史快照？访问 [今日全网热搜榜](https://feedmcp.com/zh/tools/hot-search/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)，或查看 [微博 Cookie 失效替代方案](https://feedmcp.com/zh/answers/weibo-cookie-expired-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 常见问题

### 跑完这份教程大概要花多少钱？

按基础价计算，示例一轮约 **$0.015**。分页和备用线路会影响总价，实际费用见 meta.billing。

### 需要微博开发者认证或自己的微博 Cookie 吗？

不需要。FeedMCP 只读取公开微博内容、评论与热搜，不需要微博账号登录或 Cookie，也不会触发你个人账号的风控。

### 微博评论列表接口支持设置每页条数和拉楼中楼吗？

支持。`weibo.posts.comments.list` 每页 20 条，用 `page.next_cursor` 往后翻，二级回复可调用 `weibo.comments.replies.list`（$0.003/页）。

### 怎么同时监控微博、小红书、抖音和公众号的舆情？

FeedMCP 用同一把 Key 和统一 `Post`/`Comment` 结构覆盖 16 个平台搜索和 15 个平台评论，详见 [社媒舆情 API](https://feedmcp.com/zh/social-listening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

### 没有代码基础，能在 AI 里直接完成同样的事吗？

可以。把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)装进 ChatGPT、Claude（支持 OAuth 免 Key 登录）、Cursor 或 Cherry Studio 后，用自然语言即可完成同样的查询与汇总。

## 更多指南

- [小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [抖音有 API 吗？用 Python 关键词搜视频、抓评论与查播放点赞（2026）](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [B 站有 API 吗？用 Python 搜视频、拉播放投币收藏与导出评论 CSV（2026）](https://feedmcp.com/zh/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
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
- [LinkedIn 公开数据与广告库 API Python 教程（2026）：免登录、免 Cookie 合规采集](https://feedmcp.com/zh/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Reddit API Python 教程（2026）：按次自助关键词搜索、版块热帖与评论监控](https://feedmcp.com/zh/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/weibo-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides
