---
title: "小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论 | FeedMCP"
description: "可直接运行的 Python 小红书 API 接口示例：免登录、免滑块、免 xsec_token，支持搜笔记（$0.04/次）、抓详情与翻页导出评论 CSV（$0.03/次），失败不收费，注册送 $0.10 试用。"
canonical: "https://feedmcp.com/zh/guides/xiaohongshu-api-python/"
---
[技术指南](../guides.md)


# 小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论

不需要小红书账号、住宅代理或逆向 `xsec_token`：本指南用不到 40 行 Python 直接调用 FeedMCP 小红书（RedNote）API，完成关键词搜笔记（$0.04/次）、读取笔记详情（$0.03/次）并按 `page.next_cursor` 翻页导出评论到 CSV，自带 `X-Max-Price` 限价与失败不收费保障。查看[全部 22 个小红书与蒲公英接口](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [小红书笔记搜索](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/xiaohongshu/notes/search` | $0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12） |
| [小红书笔记详情](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/xiaohongshu/notes/get` | $0.03（自动选择备用线路时 $0.07 / $0.10） |
| [小红书笔记评论](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/xiaohongshu/notes/comments/list` | $0.03（自动选择备用线路时 $0.07 / $0.10） |
| [小红书评论的回复](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/xiaohongshu/notes/comments/replies/list` | $0.03 |

## 实现步骤

### 1. 获取 API Key 并设置环境变量

在[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)注册拿 $0.10 免费额度并建一把 Key，执行 `export FEEDMCP_API_KEY="fmk_live_…"`。

### 2. 搜索目标笔记并拿到 note_id

调用 `GET /v1/xiaohongshu/notes/search`（$0.04/次）拿到按互动排序的笔记列表。

### 3. 按游标翻页抓评论并写入 CSV

循环调用 `GET /v1/xiaohongshu/notes/comments/list`（$0.03/页），把 `page.next_cursor` 传给下一页直到满足页数上限。

## 完整代码示例

```python
import csv, os, uuid, requests

API = "https://api.feedmcp.com"
HEADERS = {
    "Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}",
    "X-Max-Price": "0.04",
}

def search_notes(keyword: str):
    r = requests.get(f"{API}/v1/xiaohongshu/notes/search", params={"keyword": keyword, "sort": "likes"}, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r.json()["data"]["items"]

def export_comments(note_id: str, max_pages: int = 3, out_csv: str = "xhs_comments.csv"):
    cursor, rows = None, []
    for _ in range(max_pages):
        params = {"id": note_id, **({"cursor": cursor} if cursor else {})}
        headers = {**HEADERS, "Idempotency-Key": str(uuid.uuid4())}
        body = requests.get(f"{API}/v1/xiaohongshu/notes/comments/list", params=params, headers=headers, timeout=30).json()
        if body.get("code") != "ok":
            break
        rows.extend(body["data"]["items"])
        cursor = (body.get("page") or {}).get("next_cursor")
        if not cursor:
            break
    with open(out_csv, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["id", "author", "likes", "created_at", "text"])
        for c in rows:
            w.writerow([c["id"], (c.get("author") or {}).get("name"), c.get("likes"), c.get("created_at"), c.get("text")])
    print(f"Saved {len(rows)} comments to {out_csv}")

if __name__ == "__main__":
    notes = search_notes("camping tent")
    if notes:
        export_comments(notes[0]["id"], max_pages=3)
```

> **更省代码的方式**：也可以直接安装官方零依赖 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）调用 `client.call()`、`client.paginate()` 与跨平台 `client.search_posts()`，或在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) / [GitHub 194 接口单页速查](https://github.com/FeedMCP/feedmcp/blob/main/docs/reference.md) 中直接查阅和试调参数。

## 费用估算

按基础价计算，示例一轮约 **$0.13**。分页和备用线路会影响总价，实际费用见 meta.billing。

## 常见采集规模与预算估算

| 任务 | 涉及接口 | 预估调用数 | 预估费用 |
| --- | --- | --- | --- |
| 关键词搜 1 批笔记 + 导出首篇 3 页评论 | `notes.search` + `notes.comments.list` | 4 次 | **$0.13** |
| 单篇爆文导出约 100 条一级评论 | `notes.comments.list`（$0.03/页） | 5–10 页 | **$0.15 – $0.30** |
| 批量查询 10 个竞品博主最近笔记列表 | `users.notes.list`（$0.03/次） | 10 次 | **$0.30** |
| 蒲公英达人核心指标 + 关键词热度验号 | `pgy.creators.metrics` + `pgy.keywords.metrics` | 2 次 | **$0.12** |

遇到自建爬虫报错？查看 [小红书 461 / xsec_token 解决方案](https://feedmcp.com/zh/answers/xiaohongshu-error-461-xsec-token/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) 与 [小红书方案横向对比](https://feedmcp.com/zh/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

## 常见问题

### 跑完这份教程大概要花多少钱？

按基础价计算，示例一轮约 **$0.13**。分页和备用线路会影响总价，实际费用见 meta.billing。

### 小红书有面向普通开发者的官方公开 API 吗？

没有。小红书开放平台主要面向已入驻商家与商业投放账号，不开放公开笔记搜索与全站评论接口。通过 FeedMCP 可以按次调用 22 个免登录公开接口（含 15 个蒲公英商业数据接口）。

### Python 调小红书接口怎么避免 461 滑块和 xsec_token 报错？

FeedMCP 在服务端处理了签名、风控与令牌校验，你的 Python 脚本只需要传 `Authorization: Bearer <API_KEY>` 和普通参数（`keyword` / `id` / `cursor`），无需维护 Cookie；如果偶发上游波动会返回 `charged: false`（不扣费）。

### 除了笔记和评论，这套 Python 写法能查小红书蒲公英（PGY）数据吗？

可以。用同一把 API Key 即可调用全部 15 个蒲公英接口（达人报价/粉丝画像/笔记表现/关键词热度，均 $0.04/次），完整路径见 [小红书 22 个接口列表](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)。

### 没有代码基础，能在 AI 里直接完成同样的事吗？

可以。把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)装进 ChatGPT、Claude（支持 OAuth 免 Key 登录）、Cursor 或 Cherry Studio 后，用自然语言即可完成同样的查询与汇总。

## 更多指南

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
- [消费品牌声量周报怎么用 API 自动生成？小红书、微博、公众号讨论量 + 微信指数（2026）](https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [YouTube API Python 教程（2026）：绕过 10,000 配额、提取视频字幕与楼中楼评论](https://feedmcp.com/zh/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [LinkedIn 公开数据与广告库 API Python 教程（2026）：免登录、免 Cookie 合规采集](https://feedmcp.com/zh/guides/linkedin-public-data-ad-library-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Reddit API Python 教程（2026）：按次自助关键词搜索、版块热帖与评论监控](https://feedmcp.com/zh/guides/reddit-api-python-monitoring-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [Instagram Reels 与 TikTok Shop API Python 教程（2026）：爆款转写、评论与买家评价](https://feedmcp.com/zh/guides/instagram-tiktok-shop-reels-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides
