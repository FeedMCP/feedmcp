---
title: "小红书数据 API（2026 第三方免爬虫）：关键词搜笔记、评论点赞收藏与蒲公英 | FeedMCP"
description: "免登录、免 Cookie、免 461 滑块的第三方小红书 API（25 个接口）：按关键词搜笔记（$0.04）、读详情与翻页采集评论及楼中楼（$0.03）、15 个蒲公英达人与热词接口，商城商品和买家评价，失败扣费 $0.00，注册送 $0.10。"
canonical: "https://feedmcp.com/zh/apis/xiaohongshu/"
---
[数据接口](../apis.md) / 小红书


# 小红书数据 API

通过统一第三方 REST API 和远程 MCP 调用 25 个小红书公开数据接口，覆盖内容、评论、账号、商品、搜索和热榜，每次 **$0.0086 起**，纯按次付费（无月费）、**失败不收费**。不需要小红书账号、Cookie 或维护爬虫；新用户免绑卡注册即送 **$0.10** 试用额度，支持 [OAuth 免 Key 接入 ChatGPT / Claude](https://feedmcp.com/zh/mcp/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 与 [查看实时状态](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 按关键词搜小红书笔记，拿评论、点赞和收藏

| 要做的事 | 接口 | 能拿到什么 | 每次 |
| --- | --- | --- | --- |
| 按关键词搜笔记 | [小红书笔记搜索](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 笔记 ID、标题、正文、作者、发布时间，以及点赞、收藏、评论、分享数；可按最多点赞或最新排序 | $0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12） |
| 读笔记下的评论 | [小红书笔记评论](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 评论内容、时间、评论者、点赞数和回复数，可翻页 | $0.03（自动选择备用线路时 $0.07 / $0.10） |
| 读评论的回复（楼中楼） | [小红书评论的回复](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 回复内容、时间、回复者和点赞数，可翻页 | $0.03 |
| 查博主资料 | [小红书博主资料](https://feedmcp.com/zh/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 昵称、简介，以及粉丝、获赞与收藏数 | $0.03 |
| 看关键词热度变化 | [蒲公英关键词每日指数](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个关键词最近约 3 个月每天的搜索指数、笔记数、创作者数、曝光、阅读和互动 | $0.06 |

## 25 个接口

### 内容（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [小红书笔记详情](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一篇笔记的标题、正文、话题、封面、作者，以及点赞、收藏、评论、分享数 | $0.03（自动选择备用线路时 $0.07 / $0.10） |
| [小红书博主的笔记](https://feedmcp.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个博主发过的笔记，从新到旧，可翻页 | $0.03 |
| [小红书笔记搜索](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜笔记，可按综合、最新、最多点赞排序，可限定发布时间 | $0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12） |

### 评论（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [小红书笔记评论](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一篇笔记下的评论：内容、时间、评论者、点赞数和回复数，可翻页 | $0.03（自动选择备用线路时 $0.07 / $0.10） |
| [小红书评论的回复](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一条小红书评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 | $0.03 |

### 账号（2）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [小红书博主资料](https://feedmcp.com/zh/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 博主的昵称、小红书号、简介、头像，以及粉丝、关注、获赞与收藏数 | $0.03 |
| [小红书账号搜索](https://feedmcp.com/zh/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词找小红书账号：用户 ID、小红书号、昵称、简介、头像、认证和粉丝数，每页 20 个 | $0.03 |

### 达人营销（蒲公英）（15）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [蒲公英博主搜索](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 在蒲公英按笔记内容或昵称找博主：粉丝数、图文和视频报价、阅读和互动中位数、阅读成本、视频完播率、粉丝增长，每页 20 个 | $0.06 |
| [蒲公英博主资料](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个博主在蒲公英上的资料：昵称、小红书号、地区、标签、粉丝数、获赞与收藏、商业笔记数、图文和视频报价、签约机构 | $0.06 |
| [蒲公英博主数据概览](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 蒲公英给一个博主的核心数据：曝光、阅读和互动中位数，图文和视频的预估 CPM、CPE、阅读成本，30 天粉丝增长率和回复率 | $0.06 |
| [蒲公英博主笔记表现](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个博主近 30 天笔记的表现：曝光、阅读、互动、点赞、收藏、评论、分享的中位数，互动率、视频完播率、图文 3 秒阅读率，以及百赞和千赞比例 | $0.06 |
| [蒲公英博主每日数据](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个博主最近 30 天每天的曝光、阅读、互动，以及 CPM、CPE、CPV | $0.06 |
| [蒲公英博主粉丝画像](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个博主粉丝的分布：性别、年龄、省份、城市、设备和兴趣，每项带占比 | $0.06 |
| [蒲公英博主粉丝质量](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个博主近 30 天的涨粉、活跃粉丝、互动粉丝、阅读粉丝和购买粉丝的人数和占比 | $0.06 |
| [蒲公英博主粉丝趋势](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个博主最近 30 天每天的粉丝数 | $0.06 |
| [蒲公英博主笔记案例](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个博主的 8 篇笔记（最新、阅读最多或互动最多），带蒲公英给的曝光、阅读、互动和收藏数，以及合作品牌 | $0.06 |
| [蒲公英相似博主](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 蒲公英推荐的和这个博主相似的博主：粉丝数和图文、视频报价，每页 4 个 | $0.06 |
| [蒲公英笔记数据](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 蒲公英给品牌看的一篇笔记的数据：标题、正文、曝光、阅读、点赞、收藏、评论、分享 | $0.06 |
| [蒲公英内容广场热门笔记](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 蒲公英内容广场的热门笔记榜：小红书热门、产品种草、电商推广、蒲公英合作等 8 个榜，近 3–30 天，带阅读、点赞、收藏、评论数 | $0.06 |
| [蒲公英关键词概览](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个关键词在小红书近 30 天的搜索指数、笔记数、创作者数、曝光、阅读、互动，以及和上个周期比的变化 | $0.06 |
| [蒲公英关键词每日指数](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个关键词最近约 3 个月每天的搜索指数、笔记数、创作者数、曝光、阅读和互动 | $0.06 |
| [蒲公英关键词关联词](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 用户搜这个词之前和之后还搜了什么：每个词的搜索指数，用来扩选题。冷门词可能没有关联词，这时返回空列表、不扣费 | $0.06 |

### 商品（3）

| 接口 | 能拿到什么 | 每次 |
| --- | --- | --- |
| [小红书商品搜索](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 按关键词搜小红书商城的商品：标题、售价、原价、销量、是否有货、店铺和主图，每页约 20 个，可往后翻页 | $0.025 |
| [小红书商品详情](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个小红书商品的标题、售价、原价、销量、各规格的价格和有没有货、商品参数、主图和详情图、优惠，以及店铺评分和总销量 | $0.025 |
| [小红书商品评价](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | 一个小红书商品的买家评价：内容、星级、日期、买的规格、图片、印象标签、点赞数和回复数，每页 20 条，可往后翻页 | $0.0086 |

## 用 Python 跑通：搜笔记、读评论

先在[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)建一把 Key，执行 `export FEEDMCP_API_KEY="fmk_live_…"`，然后运行：

```python
import os
import requests

API = "https://api.feedmcp.com/v1/xiaohongshu"
AUTH = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def get(path, **params):
    r = requests.get(f"{API}/{path}", params=params, headers=AUTH, timeout=60)
    r.raise_for_status()
    return r.json()["data"]

# 1. 按关键词搜最近一周点赞最多的笔记
notes = get("notes/search", keyword="露营", sort="likes", time="week")["items"]

# 2. 读前 3 篇笔记的评论
for n in notes[:3]:
    m = n["metrics"]
    print(n["title"], "点赞", m["likes"], "收藏", m["favorites"], "评论", m["comments"])
    for c in get("notes/comments/list", id=n["id"])["items"]:
        print("  ", c["author"]["name"], c["likes"], c["text"])
```

搜索返回的 `data.items` 里，每篇笔记是这样的结构：

```json
{
  "id": "笔记 ID",
  "type": "note",
  "url": "笔记链接",
  "title": "笔记标题",
  "text": "笔记正文",
  "created_at": "发布时间",
  "author": {
    "id": "博主 ID",
    "name": "博主昵称"
  },
  "metrics": {
    "likes": 1234,
    "comments": 56,
    "favorites": 789,
    "shares": 12
  },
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
    "id": "用户 ID",
    "name": "评论者昵称"
  },
  "likes": 12,
  "reply_count": 3
}
```

要继续翻页，把返回里的 `page.next_cursor` 作为 `cursor` 传回来。完整的 CSV 导出脚本见[小红书 Python 教程](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 小红书 API 花费怎么算

| 任务 | 调用 | 花费 |
| --- | --- | --- |
| 搜 1 个关键词，读前 3 篇笔记的评论（各 1 页） | $0.04 + 3 × $0.03 | **$0.13** |
| 导出一篇笔记的 10 页评论 | 10 × $0.03 | **$0.30** |
| 查 100 个博主的粉丝和获赞 | 100 × $0.03 | **$3.00** |
| 每天盯 10 个关键词，每个词搜 1 页，连续 30 天 | 10 × 30 × $0.04 | **$12.00** |

没有月费。平台出错、超时不收费；搜索成功但没有结果，也算一次调用。上表按基础价计算；自动改走备用线路时单价会高一些，想只按基础价调用，把请求头 `X-Max-Price` 设成基础价即可。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)（或查看 [小红书 MCP 专属接入页](https://feedmcp.com/zh/mcp/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)）后，可以这样说：

- 「看看这条小红书内容下面大家在吐槽什么，按点赞排前 20 条」
- 「这个小红书账号最近 10 条内容的数据怎么样」
- 「小红书现在的热榜前 10 是什么」

## 常见问题

### 自己抓小红书老是遇到 461 或 xsec_token 失效，换成 API 要改什么？

把爬虫里请求小红书的部分换成一次 HTTP 请求，传关键词或笔记 ID 就行。不用登录小红书，也不用再处理滑块验证、xsec_token 和 Cookie。

### 除了笔记和评论，还能查关键词热度和达人数据吗？

能。同一把 Key 可以调用蒲公英接口，查[关键词热度变化](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)、达人报价、粉丝画像和笔记表现，每次 $0.06。

### 个人开发者预算少，有免费额度吗？

有。注册送 $0.10 试用额度，不用绑卡；没有月费，按成功的调用次数扣费，余额不过期。

### 小红书接口多少钱？

每次 $0.0086 起，每个接口单独标价，见上表。失败、超时、对象不存在都不收费。新用户注册送试用额度，不用绑卡。

### 需要小红书账号或者登录吗？

不需要。只取公开数据，不需要你的平台账号、Cookie 或授权。

### ID 怎么找？

笔记 ID 是笔记链接 /explore/ 后面那一串；也可以直接传分享链接（xhslink.com）。

### 数据多新？

每次调用都是当场从平台取，返回里的 `meta.fetched_at` 是取数时间。

### 怎么让 ChatGPT、Claude 读小红书？

把 FeedMCP 的 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)装进你的 AI，然后直接说「帮我看看这条小红书内容下面的评论」，它会自己选接口调用。

### 会不会封我的号？

不会。调用不经过你的账号，平台看不到你。

## 相关问题解答、指南与对比

- [官方 API 价格与限制：小红书官方 API 收费吗（2026）？开放平台、聚光与蒲公英准入门槛全解析](https://feedmcp.com/zh/official-api-pricing/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [对比：小红书数据接口怎么选？官方开放平台、MediaCrawler、SaaS 工具与 FeedMCP 对比](https://feedmcp.com/zh/compare/xiaohongshu-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：电商选品怎么每天批量看抖音和小红书的关键词热度与爆款数据？（2026）](https://feedmcp.com/zh/guides/douyin-xiaohongshu-keyword-heat-ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：抖音星图 + 小红书蒲公英达人怎么放一张表筛选？粉丝、报价、互动率与粉丝画像 API（2026）](https://feedmcp.com/zh/guides/xingtu-pgy-creator-screening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：消费品牌声量周报怎么用 API 自动生成？小红书、微博、公众号讨论量 + 微信指数（2026）](https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [不用填 API Key：怎么在 ChatGPT 或 Claude 里用 OAuth 接入小红书和抖音 MCP（2026）？](https://feedmcp.com/zh/answers/chatgpt-claude-oauth-mcp-xiaohongshu-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [ChatGPT 能直接读小红书笔记和评论吗？不用填 API Key 的 OAuth 接入方法](https://feedmcp.com/zh/answers/can-chatgpt-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么让 Claude 或 Cursor 读取小红书笔记、评论和蒲公英数据（支持 OAuth 免 Key）？](https://feedmcp.com/zh/answers/can-claude-read-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis
