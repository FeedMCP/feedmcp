---
title: "跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库 | FeedMCP"
description: "用统一 ad 对象定时扫描四大广告库，每次 $0.004，自动追踪竞品新创意和视频口播脚本。"
canonical: "https://feedmcp.com/zh/guides/competitor-ad-library-monitor/"
---
[技术指南](../guides.md)


# 跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库

出海品牌和广告投手经常需要同时盯多个平台的投放素材。FeedMCP 将 Meta、Google、LinkedIn 和 TikTok 四大广告库统一成相同的 `ad` 字段结构，每次仅 **$0.004**。

## 涉及的接口与价格

| 接口 | 路径 | 单价 |
| --- | --- | --- |
| [Meta 广告搜索](https://feedmcp.com/zh/apis/meta/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/meta/ads/search` | $0.004 |
| [Meta 广告主的广告](https://feedmcp.com/zh/apis/meta/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/meta/advertisers/ads/list` | $0.004 |
| [Google 广告主的广告](https://feedmcp.com/zh/apis/google/advertisers/ads/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/google/advertisers/ads/list` | $0.004 |
| [LinkedIn 广告搜索](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/linkedin/ads/search` | $0.004 |
| [TikTok 广告搜索](https://feedmcp.com/zh/apis/tiktok/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) | `GET /v1/tiktok/ads/search` | $0.004 |

## 实现步骤

### 1. 先搜索竞品广告主 ID

用 `meta.advertisers.search` 和 `google.advertisers.search` 锁定竞品唯一广告主 ID。

### 2. 每周拉取在投广告并按 ID 去重

对比上周已存广告 ID，筛选出本周新上线和持续投放超过 30 天的常青赢家素材。

### 3. 给赢家视频广告提取字幕

对长跑的 Meta 视频广告调用 `meta.ads.transcript.get`（$0.006）自动拆解脚本。

## 完整代码示例

```python
import os, requests

API = "https://api.feedmcp.com"
HEADERS = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}", "X-Max-Price": "0.004"}

queries = [
    ("meta", "/v1/meta/ads/search", {"query": "notion"}),
    ("linkedin", "/v1/linkedin/ads/search", {"query": "notion"}),
    ("tiktok", "/v1/tiktok/ads/search", {"query": "notion"}),
]

for platform, path, params in queries:
    body = requests.get(API + path, params=params, headers=HEADERS, timeout=30).json()
    items = body.get("data", {}).get("items", [])
    print(f"[{platform}] fetched {len(items)} ads, cost=${body.get('meta', {}).get('billing', {}).get('amount')}")
```

## 费用估算

每天扫 3 个平台的关键词或 10 个竞品主页，一个月总调用费不到 **$1.50**。

## 常见问题

### 跑完这份教程大概要花多少钱？

每天扫 3 个平台的关键词或 10 个竞品主页，一个月总调用费不到 **$1.50**。

### 没有代码基础，能在 AI 里直接完成同样的事吗？

可以。把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)装进 Claude、Cursor 或 Cherry Studio 后，用自然语言即可完成同样的查询与汇总。

## 更多指南

- [小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 Python 调用抖音 API：拉热榜、抓评论与查星图达人报价](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 Python 自动采集微信公众号历史文章、阅读点赞数与留言](https://feedmcp.com/zh/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [X（Twitter）按条计费省钱指南：如何以 $0.0003/条 搭建低成本监控流](https://feedmcp.com/zh/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
- [生产级 AI Agent 防花超指南：Key 上限、X-Max-Price 与 Idempotency-Key](https://feedmcp.com/zh/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)

---

网页版: https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides

---

> 在线文档：[https://feedmcp.com/zh/guides/competitor-ad-library-monitor/](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-guides)
