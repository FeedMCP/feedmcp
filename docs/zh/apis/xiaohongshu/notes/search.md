---
title: "小红书笔记搜索 API：每次 $0.04 起 | FeedMCP"
description: "按关键词搜笔记，可按综合、最新、最多点赞排序，可限定发布时间。 $0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12）。未限价时会在余额和 Key 上限内自动选择线路，试用账户可能优先使用高价稳定线路。只接受基础价时将 X-Max-Price 或 max_price 设为 0.04。失败免费。没有数据不收费。"
canonical: "https://feedmcp.com/zh/apis/xiaohongshu/notes/search/"
---
[数据接口](../../../apis.md) / [小红书](../../xiaohongshu.md)


# 小红书笔记搜索 API

按关键词搜笔记，可按综合、最新、最多点赞排序，可限定发布时间。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/xiaohongshu/notes/search` |
| ID | `xiaohongshu.notes.search` |
| 价格 | **$0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12）** |
| 返回 | 一页 内容（帖子）对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词 |
| `sort` | `general` / `latest` / `likes` | 否 | 排序：general 综合、latest 最新、likes 最多点赞，默认 `general` |
| `type` | `any` / `video` / `image` | 否 | 笔记类型：any 不限、video 视频、image 图文，默认 `any` |
| `time` | `any` / `day` / `week` / `half_year` | 否 | 发布时间：any 不限、day 一天内、week 一周内、half_year 半年内，默认 `any` |
| `cursor` | string | 否 | 翻页游标。第一页不传；下一页传上一页返回的 page.next_cursor。每一页单独计费 |

## 返回字段

`data.items` 是一组「内容（帖子）」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 平台上的 ID，可以直接传给这个平台的详情接口：TikTok、抖音作品 ID，YouTube 视频 ID，Instagram、Threads 短码，X 帖子 ID，Telegram「频道/编号」，Reddit 短 ID，LinkedIn 帖子的 activity 数字，Pinterest Pin 数字 ID，快手 3x 开头的作品 ID，视频号作品 ID，知乎回答、问题或文章 ID，小红书笔记 ID，BV 号，微博 ID，公众号文章 ID |
| `platform` | string | 平台：tiktok、youtube、instagram、x、threads、telegram、reddit、linkedin、facebook、pinterest、xiaohongshu、douyin、kuaishou、wechat_mp、wechat_channels、weibo、zhihu、bilibili |
| `type` | string | video 视频、note 图文笔记、article 文章、post 帖子（微博、X、Threads、Telegram、Reddit、LinkedIn、Facebook、Pinterest、Instagram 图片帖）、question 知乎问题、answer 知乎回答 |
| `url` | string | 原文链接 |
| `title` | string \| null | 标题（YouTube、Reddit、Pinterest、B 站、小红书、公众号有；知乎回答是所属问题的标题；其他平台为 null） |
| `text` | string \| null | 正文或文案 |
| `created_at` | string \| null | 发布时间，ISO 8601，UTC |
| `author.id` | string \| null | 作者 ID，可以直接传给这个平台的账号接口 |
| `author.name` | string \| null | 作者昵称 |
| `metrics.views` | number \| null | 播放或阅读数（平台不公开时为 null） |
| `metrics.likes` | number \| null | 点赞数（Reddit 是得分，Facebook 是表情回应总数） |
| `metrics.comments` | number \| null | 评论数 |
| `metrics.shares` | number \| null | 分享或转发数（X 是转帖数） |
| `metrics.quotes` | number \| null | 引用数（X、Threads） |
| `metrics.reactions` | number \| null | 表情回应总数（只有 Telegram） |
| `metrics.answers` | number \| null | 回答数（只有知乎问题） |
| `metrics.upvote_ratio` | number \| null | 点赞比例，0 到 1（只有 Reddit） |
| `metrics.repins` | number \| null | 转存数（只有 Pinterest） |
| `metrics.favorites` | number \| null | 收藏数（X 是书签数，Pinterest 是保存数） |
| `cover` | string \| null | 封面图地址 |
| `duration_seconds` | number \| null | 视频时长（秒） |
| `tags` | string[] | 话题标签（Reddit 是帖子的分类标签） |
| `community` | string \| null | 所在版块（只有 Reddit） |
| `link` | string \| null | Pin 指向的网页（只有 Pinterest） |

## 什么时候扣费

$0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12）。未限价时会在余额和 Key 上限内自动选择线路，试用账户可能优先使用高价稳定线路。只接受基础价时将 X-Max-Price 或 max_price 设为 0.04。失败免费。没有数据不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=xiaohongshu.notes.search&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/xiaohongshu/notes/search?keyword=%E9%9C%B2%E8%90%A5" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/xiaohongshu/notes/search",
    params={"keyword": "露营"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/xiaohongshu/notes/search?keyword=%E9%9C%B2%E8%90%A5", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "xiaohongshu.notes.search",
  "params": {
    "keyword": "露营"
  },
  "max_price": "0.12"
}
```

## 返回示例

示例数据是虚构的，格式和真实返回一致。

```json
{
  "code": "ok",
  "request_id": "req_7Qm2kXb9TzLp",
  "data": {
    "items": [
      {
        "id": "6752f0f6000000000700e501",
        "platform": "xiaohongshu",
        "type": "note",
        "url": "https://www.xiaohongshu.com/explore/6752f0f6000000000700e501",
        "title": "新手露营一定要带的 10 样东西 1",
        "text": "第一次露营踩过的坑都在这里了 #露营",
        "created_at": "2025-11-18T19:06:40.000Z",
        "author": {
          "id": "5ff0e6410000000001008400",
          "name": "小林去露营",
          "avatar": "https://sns-avatar.xhscdn.com/a.jpg"
        },
        "metrics": {
          "likes": 12000,
          "comments": 356,
          "favorites": 8034,
          "shares": 120
        },
        "cover": "https://sns-img.xhscdn.com/cover.jpg",
        "tags": [
          "露营"
        ]
      },
      {
        "id": "6752f0f6000000000700e502",
        "platform": "xiaohongshu",
        "type": "note",
        "url": "https://www.xiaohongshu.com/explore/6752f0f6000000000700e502",
        "title": "新手露营一定要带的 10 样东西 2",
        "text": "第一次露营踩过的坑都在这里了 #露营",
        "created_at": "2025-11-18T17:06:40.000Z",
        "author": {
          "id": "5ff0e6410000000001008400",
          "name": "小林去露营",
          "avatar": "https://sns-avatar.xhscdn.com/a.jpg"
        },
        "metrics": {
          "likes": 12000,
          "comments": 356,
          "favorites": 8034,
          "shares": 120
        },
        "cover": "https://sns-img.xhscdn.com/cover.jpg",
        "tags": [
          "露营"
        ]
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "xiaohongshu.notes.search",
    "platform": "xiaohongshu",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.04",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## 小红书的其他接口

- [小红书笔记详情](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03（自动选择备用线路时 $0.07 / $0.10）
- [小红书笔记评论](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03（自动选择备用线路时 $0.07 / $0.10）
- [小红书博主资料](https://feedmcp.com/zh/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [小红书博主的笔记](https://feedmcp.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [小红书评论的回复](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [小红书账号搜索](https://feedmcp.com/zh/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [蒲公英博主搜索](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [蒲公英博主资料](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [蒲公英博主数据概览](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [蒲公英博主笔记表现](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [蒲公英博主每日数据](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [蒲公英博主粉丝画像](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [蒲公英博主粉丝质量](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [蒲公英博主粉丝趋势](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [蒲公英博主笔记案例](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [蒲公英相似博主](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [蒲公英笔记数据](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [蒲公英内容广场热门笔记](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [蒲公英关键词概览](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [蒲公英关键词每日指数](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [蒲公英关键词关联词](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [小红书商品搜索](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [小红书商品详情](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [小红书商品评价](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0086

## 常见问题

### 小红书笔记搜索接口多少钱？

$0.04（自动选择备用线路时 $0.05 / $0.07 / $0.09 / $0.10 / $0.12）。未限价时会在余额和 Key 上限内自动选择线路，试用账户可能优先使用高价稳定线路。只接受基础价时将 X-Max-Price 或 max_price 设为 0.04。失败免费。没有数据不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

笔记 ID 是笔记链接 /explore/ 后面那一串；也可以直接传分享链接（xhslink.com）。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `xiaohongshu.notes.search`。

## 相关问题解答与指南

- [指南：小红书 API Python 教程（2026）：免 Cookie、免 461 搜笔记与导出评论](https://feedmcp.com/zh/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/xiaohongshu/notes/search/](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
