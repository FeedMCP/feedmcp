---
title: "B 站视频搜索 API：每次 $0.003 | FeedMCP"
description: "按关键词搜视频，可按综合、最多播放、最新发布排序。 成功调用一次 $0.003，空结果也算一次（搜索的空结果也是答案）。参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/bilibili/videos/search/"
---
[数据接口](../../../apis.md) / [B 站](../../bilibili.md)


# B 站视频搜索 API

按关键词搜视频，可按综合、最多播放、最新发布排序。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/bilibili/videos/search` |
| ID | `bilibili.videos.search` |
| 价格 | **$0.003** / 次 |
| 返回 | 一页 内容（帖子）对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词 |
| `sort` | `general` / `plays` / `latest` | 否 | 排序：general 综合、plays 最多播放、latest 最新，默认 `general` |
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

成功调用一次 $0.003，空结果也算一次（搜索的空结果也是答案）。参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=bilibili.videos.search&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/bilibili/videos/search?keyword=%E9%9C%B2%E8%90%A5" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/bilibili/videos/search",
    params={"keyword": "露营"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/bilibili/videos/search?keyword=%E9%9C%B2%E8%90%A5", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "bilibili.videos.search",
  "params": {
    "keyword": "露营"
  },
  "max_price": "0.003"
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
        "id": "BV1GJ411x7h1",
        "platform": "bilibili",
        "type": "video",
        "url": "https://www.bilibili.com/video/BV1GJ411x7h1",
        "title": "露营vlog 第 1 期",
        "text": "带上全套装备去山里住两晚",
        "created_at": "2025-11-17T21:06:40.000Z",
        "author": {
          "id": "546195",
          "name": "山里的阿木",
          "avatar": "https://i0.hdslb.com/face.jpg"
        },
        "metrics": {
          "views": 120000,
          "likes": 8800,
          "comments": 640,
          "shares": 210,
          "favorites": 3300,
          "coins": 1500,
          "danmaku": 900
        },
        "cover": "https://i0.hdslb.com/cover.jpg",
        "duration_seconds": 754
      },
      {
        "id": "BV1GJ411x7h2",
        "platform": "bilibili",
        "type": "video",
        "url": "https://www.bilibili.com/video/BV1GJ411x7h2",
        "title": "露营vlog 第 2 期",
        "text": "带上全套装备去山里住两晚",
        "created_at": "2025-11-16T21:06:40.000Z",
        "author": {
          "id": "546195",
          "name": "山里的阿木",
          "avatar": "https://i0.hdslb.com/face.jpg"
        },
        "metrics": {
          "views": 120000,
          "likes": 8800,
          "comments": 640,
          "shares": 210,
          "favorites": 3300,
          "coins": 1500,
          "danmaku": 900
        },
        "cover": "https://i0.hdslb.com/cover.jpg",
        "duration_seconds": 754
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "bilibili.videos.search",
    "platform": "bilibili",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "78a30834bab340f8",
    "billing": {
      "charged": true,
      "amount": "0.003",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## B 站的其他接口

- [B 站视频详情](https://feedmcp.com/zh/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [B 站视频评论](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [B 站 UP 主资料](https://feedmcp.com/zh/apis/bilibili/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [B 站 UP 主的视频](https://feedmcp.com/zh/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [B 站热搜](https://feedmcp.com/zh/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [B 站评论的回复](https://feedmcp.com/zh/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [B 站账号搜索](https://feedmcp.com/zh/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003

## 常见问题

### B 站视频搜索接口多少钱？

成功调用一次 $0.003，空结果也算一次（搜索的空结果也是答案）。参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

视频用 BV 号（BV 开头）；用户用 UID（空间链接 space.bilibili.com/ 后面的数字）。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `bilibili.videos.search`。

## 相关问题解答与指南

- [指南：B 站有 API 吗？用 Python 搜视频、拉播放投币收藏与导出评论 CSV（2026）](https://feedmcp.com/zh/guides/bilibili-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么让 AI 读取 B站视频信息、评论、UP 主作品和热门榜？](https://feedmcp.com/zh/answers/can-ai-read-bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么批量导出 B 站视频评论区和楼中楼回复？](https://feedmcp.com/zh/answers/export-bilibili-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/bilibili/videos/search/](https://feedmcp.com/zh/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
