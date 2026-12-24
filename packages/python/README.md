# FeedMCP Python SDK (`feedmcp-sdk`)

[简体中文](#简体中文) | [English](#english)

[![PyPI](https://img.shields.io/pypi/v/feedmcp-sdk.svg)](https://pypi.org/project/feedmcp-sdk/)
[![Python](https://img.shields.io/pypi/pyversions/feedmcp-sdk.svg)](https://pypi.org/project/feedmcp-sdk/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## 简体中文

**FeedMCP 官方 Python SDK（零第三方依赖）**：一把 API Key 读取 **21 个国内外社交媒体与广告平台**的公开数据（194 个接口），统一 JSON 返回结构（`Post` / `Comment` / `Account`），**免登录、免 Cookie、免逆向签名，失败调用不扣费**。

覆盖 7 大国内主流平台 + 14 个海外与广告/电商平台：
- **国内平台**：抖音（含星图达人报价 & 巨量算数）、小红书（含蒲公英达人 & 关键词热度）、微博、B站（哔哩哔哩）、知乎、微信公众号、微信视频号、微信搜一搜与微信指数、快手
- **海外与广告平台**：TikTok（含广告库 & TikTok Shop）、YouTube、Instagram、X（Twitter）、Threads、Reddit、LinkedIn、Facebook、Pinterest、Telegram、Meta 广告库、Google 广告透明中心

- **官网 / Website**：<https://feedmcp.com/?utm_source=pypi-python-sdk>（[中文页](https://feedmcp.com/zh/?utm_source=pypi-python-sdk)）
- **免费领取 $0.10 试用 Key（无需绑卡）**：<https://feedmcp.com/console/keys/?utm_source=pypi-python-sdk>
- **GitHub 独立 SDK 仓库**：<https://github.com/FeedMCP/feedmcp-python>
- **Apifox 中文在线调试文档**：<https://feedmcp.apifox.cn>
- **公开定价表**：<https://feedmcp.com/pricing/?utm_source=pypi-python-sdk>
- **实时运行状态页**：<https://feedmcp.com/status/?utm_source=pypi-python-sdk>
- **远程 MCP 地址**：`https://api.feedmcp.com/mcp`（支持 ChatGPT / Claude OAuth 2.1 免 Key 授权登录，以及 Cursor、Claude Code、Codex、WorkBuddy）

---

### 安装与初始化

```bash
pip install feedmcp-sdk
export FEEDMCP_API_KEY="fmk_live_your_api_key"
```

- 零第三方依赖，仅使用 Python 3.9+ 标准库。
- 邮箱注册即送 **$0.10 免费试用额度**（无需绑卡），按 `$0.003/次` 接口可免费调 33 次；后续按次充值最低 **$10**（支持支付宝、银行卡、Apple Pay、Google Pay），没有月费，余额永不过期。
- 内置 `max_price`（对应 HTTP 头 `X-Max-Price`）单次限价、`Idempotency-Key` 24 小时防重扣、以及每把 Key 的总花费上限。

---

### 7 大国内平台实战示例：关键词搜索 + 评论导出 CSV（直接可运行）

完整脚本均保存在 [`examples/`](https://github.com/FeedMCP/feedmcp-python/tree/main/examples) 目录，所有平台返回统一的 `Post` 和 `Comment` 字段，导出到 UTF-8 BOM CSV 后可直接用 Excel 打开不乱码。

| # | 平台 | 示例脚本 | 涉及接口与参考单价 |
|---|---|---|---|
| 1 | **抖音** | [`01_douyin_search_comments_csv.py`](https://github.com/FeedMCP/feedmcp-python/blob/main/examples/01_douyin_search_comments_csv.py) | `douyin.videos.search` ($0.03) + `douyin.videos.comments.list` ($0.003/页) |
| 2 | **小红书** | [`02_xiaohongshu_search_comments_csv.py`](https://github.com/FeedMCP/feedmcp-python/blob/main/examples/02_xiaohongshu_search_comments_csv.py) | `xiaohongshu.notes.search` ($0.04) + `xiaohongshu.notes.comments.list` ($0.03/页) |
| 3 | **微博** | [`03_weibo_search_comments_csv.py`](https://github.com/FeedMCP/feedmcp-python/blob/main/examples/03_weibo_search_comments_csv.py) | `weibo.posts.search` ($0.003) + `weibo.posts.comments.list` ($0.003/页) |
| 4 | **B站（哔哩哔哩）** | [`04_bilibili_search_comments_csv.py`](https://github.com/FeedMCP/feedmcp-python/blob/main/examples/04_bilibili_search_comments_csv.py) | `bilibili.videos.search` ($0.003) + `bilibili.videos.get` ($0.003) + `bilibili.videos.comments.list` ($0.003/页) |
| 5 | **知乎** | [`05_zhihu_search_answers_comments_csv.py`](https://github.com/FeedMCP/feedmcp-python/blob/main/examples/05_zhihu_search_answers_comments_csv.py) | `zhihu.posts.search` ($0.003) + `zhihu.answers.get` ($0.003) + `zhihu.answers.comments.list` ($0.003/页) |
| 6 | **微信公众号** | [`06_wechat_mp_search_stats_csv.py`](https://github.com/FeedMCP/feedmcp-python/blob/main/examples/06_wechat_mp_search_stats_csv.py) | `wechat_mp.articles.search` ($0.03) + `wechat_mp.articles.stats` ($0.03) + `wechat_mp.articles.comments.list` ($0.03/页) |
| 7 | **微信视频号** | [`07_wechat_channels_search_comments_csv.py`](https://github.com/FeedMCP/feedmcp-python/blob/main/examples/07_wechat_channels_search_comments_csv.py) | `wechat_channels.videos.search` ($0.03) / `wechat.accounts.search` ($0.03) + `wechat_channels.users.videos.list` ($0.03) + `wechat_channels.videos.comments.list` ($0.03/页) |
| 8 | **国内 8 平台聚合** | [`08_cross_platform_monitoring_csv.py`](https://github.com/FeedMCP/feedmcp-python/blob/main/examples/08_cross_platform_monitoring_csv.py) | `search.posts`（一次请求搜国内 8 平台，$0.0865/次） |

---

#### 1. 抖音：关键词搜视频 + 翻页导出评论 CSV（免 `a_bogus` / Cookie）

```python
import csv
from feedmcp import FeedMCPClient

client = FeedMCPClient()  # 读取环境变量 FEEDMCP_API_KEY

# ① 关键词搜索抖音视频（$0.03/次）
search = client.call("douyin.videos.search", {"keyword": "露营帐篷", "sort": "likes"}, max_price="0.03")
videos = search["data"]["items"]

# ② 对点赞最高的第 1 条视频翻页抓评论并导出 CSV（$0.003/页）
video = videos[0]
rows = []
for c in client.iter_items("douyin.videos.comments.list", {"id": video["id"], "limit": 20}, max_pages=3, max_price="0.003"):
    rows.append({
        "video_id": video["id"],
        "video_title": video.get("text") or video.get("title") or "",
        "video_likes": (video.get("metrics") or {}).get("likes"),
        "comment_id": c["id"],
        "author": (c.get("author") or {}).get("name") or "",
        "likes": c.get("likes"),
        "reply_count": c.get("reply_count"),
        "created_at": c.get("created_at") or "",
        "text": c.get("text") or "",
    })

with open("douyin_comments.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["comment_id", "text"])
    w.writeheader()
    w.writerows(rows)
print(f"已导出 {len(rows)} 条抖音评论 -> douyin_comments.csv")
```

#### 2. 小红书：关键词搜笔记 + 翻页导出评论 CSV（免 461 / `xsec_token`）

```python
import csv
from feedmcp import FeedMCPClient

client = FeedMCPClient()

# ① 关键词搜索小红书笔记（$0.04/次）
notes = client.call(
    "xiaohongshu.notes.search",
    {"keyword": "敏感肌防晒", "sort": "likes", "time": "week"},
    max_price="0.04",
)["data"]["items"]

# ② 抓首篇笔记评论（$0.03/页）并导出 CSV
note = notes[0]
rows = []
for c in client.iter_items("xiaohongshu.notes.comments.list", {"id": note["id"], "sort": "likes"}, max_pages=3, max_price="0.03"):
    rows.append({
        "note_id": note["id"],
        "note_title": note.get("title") or "",
        "note_url": note.get("url") or "",
        "comment_id": c["id"],
        "author": (c.get("author") or {}).get("name") or "",
        "likes": c.get("likes"),
        "reply_count": c.get("reply_count"),
        "created_at": c.get("created_at") or "",
        "text": c.get("text") or "",
    })

with open("xiaohongshu_comments.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["comment_id", "text"])
    w.writeheader()
    w.writerows(rows)
print(f"已导出 {len(rows)} 条小红书评论 -> xiaohongshu_comments.csv")
```

> 需要把小红书评论 + 楼中楼二级回复一键导出成带多工作表的 `.xlsx` Excel？直接使用零依赖专用工具：[FeedMCP/xiaohongshu-comments-export](https://github.com/FeedMCP/xiaohongshu-comments-export)。

#### 3. 微博：关键词实时搜博文 + 评论导出 CSV（免 Cookie）

```python
import csv
from feedmcp import FeedMCPClient

client = FeedMCPClient()

# ① 关键词搜索微博（$0.003/次）
posts = client.call("weibo.posts.search", {"keyword": "新能源汽车"}, max_price="0.003")["data"]["items"]

# ② 只对评论数 > 0 的微博拉取评论（$0.003/页）
rows = []
for post in [p for p in posts if ((p.get("metrics") or {}).get("comments") or 0) > 0][:3]:
    for c in client.iter_items("weibo.posts.comments.list", {"id": post["id"], "limit": 20}, max_pages=2, max_price="0.003"):
        rows.append({
            "post_id": post["id"],
            "post_url": post.get("url") or "",
            "comment_id": c["id"],
            "author": (c.get("author") or {}).get("name") or "",
            "likes": c.get("likes"),
            "created_at": c.get("created_at") or "",
            "text": c.get("text") or "",
        })

with open("weibo_comments.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["comment_id", "text"])
    w.writeheader()
    w.writerows(rows)
print(f"已导出 {len(rows)} 条微博评论 -> weibo_comments.csv")
```

#### 4. B站（哔哩哔哩）：搜视频 + 播放/投币/收藏 + 评论导出 CSV（免 WBI / 412）

```python
import csv
from feedmcp import FeedMCPClient

client = FeedMCPClient()

# ① 搜索 B 站视频（$0.003/次）
videos = client.call("bilibili.videos.search", {"keyword": "机械键盘测评", "sort": "plays"}, max_price="0.003")["data"]["items"]

# ② 获取视频详情（含播放 views、投币 coins、收藏 favorites、弹幕 danmaku，$0.003/次）
bvid = videos[0]["id"]
detail = client.call("bilibili.videos.get", {"id": bvid}, max_price="0.003")["data"]["item"]
m = detail.get("metrics") or {}
print(detail["title"], "播放:", m.get("views"), "投币:", m.get("coins"), "收藏:", m.get("favorites"))

# ③ 翻页导出视频评论 CSV（$0.003/页）
rows = []
for c in client.iter_items("bilibili.videos.comments.list", {"id": bvid}, max_pages=3, max_price="0.003"):
    rows.append({
        "bvid": bvid,
        "video_title": detail.get("title") or "",
        "views": m.get("views"),
        "coins": m.get("coins"),
        "favorites": m.get("favorites"),
        "comment_id": c["id"],
        "author": (c.get("author") or {}).get("name") or "",
        "likes": c.get("likes"),
        "reply_count": c.get("reply_count"),
        "created_at": c.get("created_at") or "",
        "text": c.get("text") or "",
    })

with open("bilibili_comments.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["comment_id", "text"])
    w.writeheader()
    w.writerows(rows)
print(f"已导出 {len(rows)} 条 B 站评论 -> bilibili_comments.csv")
```

#### 5. 知乎：搜回答 + 回答全文 + 评论导出 CSV

```python
import csv
from feedmcp import FeedMCPClient

client = FeedMCPClient()

# ① 关键词搜索知乎回答/文章（$0.003/次）
hits = client.call("zhihu.posts.search", {"keyword": "降噪耳机值不值得买"}, max_price="0.003")["data"]["items"]
answers = [x for x in hits if x.get("type") == "answer"]

# ② 拉取高赞回答全文与评论（各 $0.003/次）
ans = client.call("zhihu.answers.get", {"id": answers[0]["id"]}, max_price="0.003")["data"]["item"]
rows = []
for c in client.iter_items("zhihu.answers.comments.list", {"id": ans["id"], "limit": 20}, max_pages=3, max_price="0.003"):
    rows.append({
        "answer_id": ans["id"],
        "question_title": ans.get("title") or "",
        "answer_likes": (ans.get("metrics") or {}).get("likes"),
        "comment_id": c["id"],
        "author": (c.get("author") or {}).get("name") or "",
        "likes": c.get("likes"),
        "created_at": c.get("created_at") or "",
        "text": c.get("text") or "",
    })

with open("zhihu_comments.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["comment_id", "text"])
    w.writeheader()
    w.writerows(rows)
print(f"已导出 {len(rows)} 条知乎评论 -> zhihu_comments.csv")
```

#### 6. 微信公众号：搜文章 + 阅读点赞数据 + 精选留言导出 CSV

```python
import csv
from feedmcp import FeedMCPClient

client = FeedMCPClient()

# ① 关键词搜索公众号文章（$0.03/次）
articles = client.call("wechat_mp.articles.search", {"keyword": "AI Agent", "sort": "hot"}, max_price="0.03")["data"]["items"]
url = articles[0]["url"]

# ② 获取阅读/点赞/在看数据（$0.03/次）与精选留言（$0.03/页）
stats = client.call("wechat_mp.articles.stats", {"url": url}, max_price="0.03")["data"]["item"]
rows = []
for c in client.iter_items("wechat_mp.articles.comments.list", {"url": url}, max_pages=2, max_price="0.03"):
    rows.append({
        "title": articles[0].get("title") or "",
        "url": url,
        "reads": stats.get("reads"),
        "likes": stats.get("likes"),
        "wows": stats.get("wows"),
        "comment_id": c["id"],
        "author": (c.get("author") or {}).get("name") or "",
        "comment_likes": c.get("likes"),
        "created_at": c.get("created_at") or "",
        "text": c.get("text") or "",
    })

with open("wechat_mp_comments.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["comment_id", "text"])
    w.writeheader()
    w.writerows(rows)
print(f"已导出 {len(rows)} 条公众号精选留言 -> wechat_mp_comments.csv")
```

> 需要把某个公众号的全部历史文章批量导出成 Markdown + CSV / Excel（带阅读数和留言）？直接使用专用工具：[FeedMCP/wechat-article-export](https://github.com/FeedMCP/wechat-article-export)。

#### 7. 微信视频号：搜视频导出 CSV + 按账号拉作品与评论导出 CSV

```python
import csv
from feedmcp import FeedMCPClient

client = FeedMCPClient()

# 方式 A：直接按关键词搜视频号作品（$0.03/次）
videos = client.call("wechat_channels.videos.search", {"keyword": "咖啡机测评", "sort": "hot"}, max_price="0.03")["data"]["items"]

# 方式 B：按名称找视频号账号 -> 拉作品列表拿数字 object_id -> 翻页导评论（各 $0.03/次）
accounts = client.call("wechat.accounts.search", {"keyword": "咖啡", "type": "channels"}, max_price="0.03")["data"]["items"]
channel_videos = client.call("wechat_channels.users.videos.list", {"id": accounts[0]["id"]}, max_price="0.03")["data"]["items"]
vid = channel_videos[0]

rows = []
for c in client.iter_items("wechat_channels.videos.comments.list", {"id": vid["id"]}, max_pages=2, max_price="0.03"):
    rows.append({
        "video_id": vid["id"],
        "video_text": vid.get("text") or "",
        "comment_id": c["id"],
        "author": (c.get("author") or {}).get("name") or "",
        "likes": c.get("likes"),
        "reply_count": c.get("reply_count"),
        "created_at": c.get("created_at") or "",
        "text": c.get("text") or "",
    })

with open("wechat_channels_comments.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["comment_id", "text"])
    w.writeheader()
    w.writerows(rows)
print(f"已导出 {len(rows)} 条视频号评论 -> wechat_channels_comments.csv")
```

---

### 跨平台聚合搜索：一次调用同时搜国内 8 个平台

```python
from feedmcp import FeedMCPClient

client = FeedMCPClient()

# "cn" = 微博、小红书、抖音、快手、B站、知乎、公众号、视频号
res = client.search_posts("瑞幸咖啡", "cn", sort="latest")
for post in res["data"]["items"]:
    print(post["platform"], post["created_at"], (post.get("title") or post.get("text") or "")[:60])

print(res["meta"]["platforms"])  # 每个平台是否成功、返回条数、实收费用（失败平台不收费）
```

### 免费发现接口 & CLI

```python
client.find("小红书 评论")                        # 免费，无需 Key
client.describe("xiaohongshu.notes.comments.list")  # 免费，查看参数与价格
client.status()                                   # 免费，查看 21 个平台实时状态
```

```bash
feedmcp find "抖音 评论"
feedmcp search "瑞幸咖啡" --platforms cn
feedmcp call bilibili.videos.search -p keyword=Python --max-price 0.003
feedmcp account
```

### 相关开源工具（FeedMCP 生态）

- [FeedMCP/wechat-article-export](https://github.com/FeedMCP/wechat-article-export) — 微信公众号历史文章批量导出 Markdown / CSV / Excel（含阅读数、点赞、在看、精选留言）
- [FeedMCP/xiaohongshu-comments-export](https://github.com/FeedMCP/xiaohongshu-comments-export) — 小红书笔记评论与楼中楼一键导出 Excel（`.xlsx`）/ CSV（含 AI 分析脱敏模式）
- [FeedMCP/feedmcp](https://github.com/FeedMCP/feedmcp) — FeedMCP 完整文档、OpenAPI 规范与 MCP 接入配置

> 说明：FeedMCP（`feedmcp.com`）是社交媒体公开数据 API 与 MCP 服务，不是 RSS 阅读器。

---

## English

Official zero-dependency Python SDK and CLI for [FeedMCP](https://feedmcp.com/?utm_source=github-python-sdk) — one API key for **21 Chinese and global social media & ad library platforms (194 endpoints)** with a unified JSON schema (`Post`, `Comment`, `Account`) and failed calls always free.

```bash
pip install feedmcp-sdk
export FEEDMCP_API_KEY="fmk_live_your_api_key"
```

```python
from feedmcp import FeedMCPClient

client = FeedMCPClient()

# Cross-platform keyword search ("cn", "global", "all", or a list of platform slugs)
res = client.search_posts("Luckin Coffee", ["weibo", "douyin", "tiktok", "reddit"], sort="latest")

# Free discovery (no API key needed)
client.find("xiaohongshu comments")
client.describe("xiaohongshu.notes.comments.list")

# Auto-paginated item iteration with per-call price cap and automatic Idempotency-Key
for comment in client.iter_items("douyin.videos.comments.list", {"id": "7372484719365098803"}, max_pages=3, max_price="0.003"):
    print(comment["id"], comment.get("likes"), comment.get("text"))
```

- Get $0.10 free trial credit (no credit card): <https://feedmcp.com/console/keys/?utm_source=github-python-sdk>
- Full docs & 194-endpoint reference: <https://feedmcp.com/docs/?utm_source=github-python-sdk>
- Runnable scripts for 7 Chinese platforms + cross-platform monitoring: [`examples/`](https://github.com/FeedMCP/feedmcp-python/tree/main/examples)

License: MIT.
