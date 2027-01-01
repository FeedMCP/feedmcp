---
title: "抖音数据 API（2026 第三方免爬虫）：关键词搜视频、评论、播放量与星图达人 | FeedMCP"
description: "免 Cookie、免 a_bogus 签名的第三方抖音数据 API（31 个接口）：关键词搜视频（$0.03）、视频详情/播放点赞、分页评论与二级回复、热榜与账号资料（$0.003）、星图达人报价与巨量算数指数，抖音商城商品搜索和详情，失败不收费，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/douyin/"
---
[数据接口](../apis.md) / 抖音


# 抖音数据 API

通过统一第三方 REST API 和远程 MCP 调用 31 个抖音公开数据接口，覆盖内容、评论、账号、商品、搜索和热榜，每次 **$0.003 起**，纯按次付费（无月费）、**失败不收费**。不需要抖音账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 按关键词搜抖音视频，拿评论、点赞和播放量

| 要做的事 | 接口 | 能拿到什么 | 每次 |
| --- | --- | --- | --- |
| 按关键词搜视频 | [抖音视频搜索](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 作品 ID、文案、作者、发布时间，以及点赞、评论、分享、收藏数；可按最多点赞或最新发布排序 | $0.03 |
| 读视频下的评论 | [抖音作品评论](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 评论内容、时间、评论者、点赞数和回复数，每页默认 20 条，可翻页 | $0.003 |
| 查播放量和完播率 | [星图视频数据报告](https://feedmcp.com/zh/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 播放量、完播率、互动率，按作品 ID 查 | $0.006 |
| 查作者账号 | [抖音账号资料](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 昵称、抖音号、简介，以及粉丝、获赞和作品数 | $0.003 |

抖音不公开播放量，所以搜索和详情接口里的 `metrics.views` 是 `null`。需要播放量时，用作品 ID 再查一次星图视频数据报告，查不到不收费。

## 31 个接口

### 内容（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [抖音作品详情](https://feedmcp.com/zh/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个作品的文案、话题、封面、时长、作者，以及播放、点赞、评论、分享、收藏数 | $0.003 |
| [抖音账号的作品](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个账号发过的作品，从新到旧，可翻页 | $0.003 |
| [抖音视频搜索](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜视频，可按综合、最多点赞、最新发布排序，可限定发布时间 | $0.03 |

### 评论（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [抖音作品评论](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个作品下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.003 |
| [抖音评论的回复](https://feedmcp.com/zh/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条抖音评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.003 |

### 账号（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [抖音账号资料](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 账号的昵称、抖音号、简介、头像、认证，以及粉丝、关注、作品、获赞数 | $0.003 |
| [抖音账号搜索](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词找抖音账号：sec_user_id、昵称、头像，以及粉丝、获赞和作品数，每页 30 个 | $0.003 |

### 达人营销（星图）（12）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [抖音账号换星图 ID](https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 用抖音账号的 sec_user_id（或主页链接）查它在星图上的达人 ID，星图类接口都要这个 ID | $0.003 |
| [星图达人搜索](https://feedmcp.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 在星图达人广场按昵称或内容找达人：粉丝数、报价、预期播放、互动率、完播率、CPM 和星图指数，每页 20 个，可按粉丝数筛选 | $0.006 |
| [星图达人资料](https://feedmcp.com/zh/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个星图达人的昵称、头像、性别、地区、粉丝数、内容标签，以及对应的抖音账号 | $0.006（自动选择备用线路时 $0.07） |
| [星图达人报价](https://feedmcp.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个达人在星图上每种合作的报价：植入视频、定制视频、短剧、共创等，含原价和结算方式（人民币） | $0.06 |
| [星图达人粉丝画像](https://feedmcp.com/zh/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个达人粉丝的分布：性别、年龄、省份、城市、城市等级、设备品牌、兴趣和八大人群，每项带人数和占比 | $0.006 |
| [星图达人观众画像](https://feedmcp.com/zh/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 看过这个达人作品的观众分布：性别、年龄、地域、城市等级、设备、兴趣和八大人群 | $0.006 |
| [星图达人传播数据](https://feedmcp.com/zh/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个达人近期作品的播放中位数、平均点赞评论分享、互动率、完播率、平均观看时长，以及预估 CPM 和 CPE | $0.006（自动选择备用线路时 $0.15） |
| [星图达人性价比](https://feedmcp.com/zh/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 星图对一个达人的预估播放量和预估 CPM、CPE（21-60 秒和 60 秒以上视频，人民币） | $0.01 |
| [星图达人内容分布](https://feedmcp.com/zh/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个达人近期作品都是什么内容：每个内容类型的作品数和占比 | $0.006 |
| [星图达人的作品](https://feedmcp.com/zh/apis/douyin/xingtu/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个达人的作品，带星图给的播放量、点赞、评论、完播率和互动率，每页 20 条 | $0.006 |
| [星图相似达人](https://feedmcp.com/zh/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 星图推荐的和这个达人内容相近的达人：粉丝数、预期播放、星图指数和 CPM | $0.003 |
| [星图视频数据报告](https://feedmcp.com/zh/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 星图对一条抖音视频的数据：播放量、点赞、评论、分享、收藏、完播率、互动率和时长 | $0.006 |

### 巨量算数（指数）（9）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [巨量算数关键词指数](https://feedmcp.com/zh/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 1–5 个关键词在抖音每天的综合指数和搜索指数，默认最近 30 天，可限定省份。只有巨量算数收录的词才有数据，搜索量很小的长尾词查不到 | $0.01 |
| [巨量算数关联词](https://feedmcp.com/zh/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 和一个关键词关联最强的词（按周算）：关联度排名、搜索指数和关联度变化。只有巨量算数收录的词才有数据，搜索量很小的长尾词查不到 | $0.003 |
| [巨量算数关键词人群画像](https://feedmcp.com/zh/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 在抖音搜和看这个关键词的人：年龄、性别、省份、城市、城市等级和兴趣分布，每项带占比和 TGI | $0.003 |
| [巨量算数实时热点](https://feedmcp.com/zh/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 巨量算数的实时热点榜或上升最快的热点榜，约 30 条：热点、热度指数和分类 | $0.003 |
| [巨量算数高指数视频](https://feedmcp.com/zh/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 巨量算数为一个关键词推荐的高指数视频：文案、作者、点赞、指数、时长，可只看低粉爆款、高完播、高涨粉或高点赞的 | $0.003 |
| [巨量算数达人核心指标](https://feedmcp.com/zh/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个达人近 7 天和近 30 天平均每天的点赞、涨粉、分享和评论，以及环比变化 | $0.003 |
| [巨量算数达人粉丝画像](https://feedmcp.com/zh/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个达人粉丝的性别、年龄、省份、城市、城市等级、设备品牌、设备价格和兴趣，每项带占比和 TGI | $0.003 |
| [巨量算数达人热门视频](https://feedmcp.com/zh/apis/douyin/index/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个达人在一段时间（最多 30 天）里的热门视频，可按点赞、评论、分享、涨粉、指数或发布时间排，每类 12 条 | $0.003 |
| [抖音账号每日数据](https://feedmcp.com/zh/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个抖音账号最近一段时间每天新增的点赞、作品、评论或分享数 | $0.003 |

### 商品（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [抖音商品详情](https://feedmcp.com/zh/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个抖音商城商品的标题、售价、原价、销量、规格选项、商品参数、主图和详情图、运费、服务保障和店铺 | $0.025 |
| [抖音商品搜索](https://feedmcp.com/zh/apis/douyin/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜抖音商城商品：标题、价格、主图、店铺和搜索名次，平台给出时还有近 30 天销量、好评率和类目。只有第一页，约 10–30 个 | $0.0124 |

### 热榜（1）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [抖音热榜](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 抖音热榜此刻的热点词：排名、热度和标签 | $0.003 |

## 用 Python 跑通：搜视频、读评论、查播放量

先在[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)建一把 Key，执行 `export FEEDMCP_API_KEY="fmk_live_…"`，然后运行：

```python
import os
import requests

API = "https://api.feedmcp.com/v1/douyin"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def get(path, **params):
    r = requests.get(f"{API}/{path}", params=params, headers=AUTH, timeout=60)
    r.raise_for_status()
    return r.json()["data"]

# 1. 按关键词搜最近一周点赞最多的视频
videos = get("videos/search", keyword="露营", sort="likes", time="week")["items"]

# 2. 读前 5 条视频的评论
for v in videos[:5]:
    m = v["metrics"]
    print(v["text"], "点赞", m["likes"], "评论", m["comments"], "收藏", m["favorites"])
    for c in get("videos/comments/list", id=v["id"])["items"]:
        print("  ", c["author"]["name"], c["likes"], c["text"])

# 3. 查第一条视频的播放量和完播率
report = get("xingtu/videos/report/get", id=videos[0]["id"])["item"]
print("播放量", report["metrics"]["views"], "完播率", report["metrics"]["completion_rate"])
```

搜索返回的 `data.items` 里，每条视频是这样的结构：

```json
{
  "id": "作品 ID",
  "type": "video",
  "url": "作品链接",
  "text": "视频文案",
  "created_at": "发布时间",
  "author": {
    "id": "sec_user_id",
    "name": "作者昵称"
  },
  "metrics": {
    "likes": 1234,
    "comments": 56,
    "shares": 7,
    "favorites": 89
  },
  "duration_seconds": 35,
  "tags": [
    "话题"
  ]
}
```

每条评论的结构：

```json
{
  "id": "评论 ID",
  "text": "评论内容",
  "created_at": "评论时间",
  "author": {
    "id": "sec_user_id",
    "name": "评论者昵称"
  },
  "likes": 12,
  "reply_count": 3
}
```

要继续翻页，把返回里的 `page.next_cursor` 作为 `cursor` 传回来。完整的 CSV 导出脚本见[抖音 Python 教程](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 抖音 API 花费怎么算

| 任务 | 调用 | 花费 |
| --- | --- | --- |
| 搜 1 个关键词，读前 5 条视频的评论（各 1 页），再查这 5 条的播放量 | $0.03 + 5 × $0.003 + 5 × $0.006 | **$0.075** |
| 导出一条视频的前 100 条评论 | 5 页 × $0.003 | **$0.015** |
| 查 100 个抖音账号的粉丝和获赞 | 100 × $0.003 | **$0.30** |
| 每天盯 10 个关键词，每个词搜 1 页，连续 30 天 | 10 × 30 × $0.03 | **$9.00** |

没有月费。平台出错、超时不收费；搜索成功但没有结果，也算一次调用。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [抖音 MCP 专属接入页](https://feedmcp.com/zh/mcp/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这条抖音内容下面大家在吐槽什么，按点赞排前 20 条」
- 「这个抖音账号最近 10 条内容的数据怎么样」
- 「抖音现在的热榜前 10 是什么」

## 常见问题

### 抖音 API 能拿到播放量吗？

能。搜索和详情接口返回点赞、评论、分享和收藏数；播放量和完播率用[星图视频数据报告](https://feedmcp.com/zh/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)按作品 ID 查，每次 $0.006，查不到不收费。

### 爬虫的 Cookie、msToken 和 a_bogus 老是失效，换成 API 要改什么？

把爬虫里请求抖音的部分换成一次 HTTP 请求，传关键词或作品 ID 就行。不用登录抖音，也不用再维护 Cookie、msToken、a_bogus 签名和代理。

### 个人开发者预算少，有免费额度吗？

有。注册送 $0.10 试用额度，不用绑卡；没有月费，按成功的调用次数扣费，余额不过期。

### 抖音接口多少钱？

每次 $0.003 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要抖音账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

作品 ID 是视频链接 /video/ 后面的数字；账号用主页链接 /user/ 后面的 sec_user_id，不是抖音号。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读抖音？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条抖音内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [对比：抖音数据采集 API 哪家好（2026）？官方开放平台、第三方 API、自建爬虫与 FeedMCP 对比](https://feedmcp.com/zh/compare/douyin-and-tiktok-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：抖音有 API 吗？用 Python 关键词搜视频、抓评论与查播放点赞（2026）](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：电商选品怎么每天批量看抖音和小红书的关键词热度与爆款数据？（2026）](https://feedmcp.com/zh/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：抖音星图 + 小红书蒲公英达人怎么放一张表筛选？粉丝、报价、互动率与粉丝画像 API（2026）](https://feedmcp.com/zh/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么让 ChatGPT、Claude 等 AI 读取抖音视频、评论、热榜和星图达人数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-ai-read-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么低成本导出抖音视频评论区数据做用户反馈分析？](https://feedmcp.com/zh/answers/export-douyin-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis
