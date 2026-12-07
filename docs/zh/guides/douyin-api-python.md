---
title: "用 Python 调用抖音 API：拉热榜、抓评论与查星图达人报价 | FeedMCP"
description: "无需 a_bogus 签名：用 Python 一次跑通抖音热榜、视频评论和星图达人报价查询。"
canonical: "https://feedmcp.com/zh/guides/douyin-api-python/"
---
[技术指南](../guides.md)


# 用 Python 调用抖音 API：拉热榜、抓评论与查星图达人报价

抖音基础接口在 FeedMCP 上仅 **$0.002/次**，星图达人画像 **$0.004/次**、刊例报价 **$0.04/次**。下面演示如何用 Python 一套代码同时拉热榜、抓评论和查达人星图信息。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [抖音热榜](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/trends/list` | $0.002 |
| [抖音作品评论](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/videos/comments/list` | $0.002 |
| [抖音账号搜索](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/users/search` | $0.002 |
| [抖音账号换星图 ID](https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/xingtu/creators/lookup` | $0.002 |
| [星图达人报价](https://feedmcp.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/douyin/xingtu/creators/rates/get` | $0.04 |

## 实现步骤

### 1. 拉取实时抖音热榜

调用 `GET /v1/douyin/trends/list`（$0.002）获取当前热点词和热度值。

### 2. 抓取目标视频评论

调用 `GET /v1/douyin/videos/comments/list`（$0.002/页）分析观众反馈。

### 3. 把抖音账号换成星图 ID 并查报价

用 `douyin.xingtu.creators.lookup`（$0.002）拿星图 ID，再调 `douyin.xingtu.creators.rates.get`（$0.04）查达人官方刊例价。

## 完整代码示例

```python
import os, requests

API = "https://api.feedmcp.com"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

trends = requests.get(f"{API}/v1/douyin/trends/list", headers={**AUTH, "X-Max-Price": "0.002"}, timeout=30).json()
for item in trends["data"]["items"][:5]:
    print(item["rank"], item["title"], item.get("score"))

# 查达人：先搜抖音用户拿 sec_uid，再换星图 ID
users = requests.get(
    f"{API}/v1/douyin/users/search",
    params={"query": "户外露营"},
    headers={**AUTH, "X-Max-Price": "0.002"},
    timeout=30,
).json()
first = users["data"]["items"][0]
print("Found creator:", first["name"], first["id"], "followers:", first.get("followers"))
```

## 费用估算

热榜 + 搜达人共 2 次调用，总计仅 **$0.004**；如果进一步查 1 位达人的星图刊例价额外花 **$0.04**。

## 常见问题

### 跑完这份教程大概要花多少钱？

热榜 + 搜达人共 2 次调用，总计仅 **$0.004**；如果进一步查 1 位达人的星图刊例价额外花 **$0.04**。

### 没有代码基础，能在 AI 里直接完成同样的事吗？

可以。把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)装进 Claude、Cursor 或 Cherry Studio 后，用自然语言即可完成同样的查询与汇总。

## 更多指南

- [小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 Python 自动采集微信公众号历史文章、阅读点赞数与留言](https://feedmcp.com/zh/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [X（Twitter）按条计费省钱指南：如何以 $0.0003/条 搭建低成本监控流](https://feedmcp.com/zh/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [生产级 AI Agent 防花超指南：Key 上限、X-Max-Price 与 Idempotency-Key](https://feedmcp.com/zh/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides

---

> 在线文档：[https://feedmcp.com/zh/guides/douyin-api-python/](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
