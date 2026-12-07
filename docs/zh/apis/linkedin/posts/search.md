---
title: "LinkedIn 帖子搜索 API：每次 $0.004 | FeedMCP"
description: "按关键词找公开帖子，带作者、时间、点赞和评论数；结果来自搜索引擎收录的 LinkedIn 页面。 成功调用一次 $0.004，空结果也算一次（搜索的空结果也是答案）。参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/linkedin/posts/search/"
---
[数据接口](../../../apis.md) / [LinkedIn](../../linkedin.md)


# LinkedIn 帖子搜索 API

按关键词找公开帖子，带作者、时间、点赞和评论数；结果来自搜索引擎收录的 LinkedIn 页面。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/linkedin/posts/search` |
| ID | `linkedin.posts.search` |
| 价格 | **$0.004** / 次 |
| 返回 | 一页 内容（帖子）对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 结果来自搜索引擎收录的 LinkedIn 公开页面，不是 LinkedIn 自己的搜索，所以不全。每页 10 条，最多翻到第 11 页。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词 |
| `time` | `any` / `hour` / `day` / `week` / `month` / `year` | 否 | 发布时间：any 不限、hour、day、week、month、year，默认 `any` |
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

成功调用一次 $0.004，空结果也算一次（搜索的空结果也是答案）。参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=linkedin.posts.search&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/linkedin/posts/search?keyword=camping" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/linkedin/posts/search",
    params={"keyword": "camping"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/linkedin/posts/search?keyword=camping", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "linkedin.posts.search",
  "params": {
    "keyword": "camping"
  },
  "max_price": "0.004"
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
        "id": "7528369866056269821",
        "platform": "linkedin",
        "type": "post",
        "url": "https://www.linkedin.com/posts/jane-trail_outdoor-activity-7528369866056269821-abcd",
        "title": null,
        "text": "What we learned shipping 10,000 tents this season #outdoorgear 1",
        "created_at": "2026-11-17T08:14:06.415Z",
        "author": {
          "id": "jane-trail",
          "name": "Jane Trail",
          "avatar": "https://media.licdn.com/a.jpg"
        },
        "metrics": {
          "likes": 41,
          "comments": 6
        },
        "cover": null,
        "tags": [
          "outdoorgear"
        ]
      },
      {
        "id": "7528369866056269822",
        "platform": "linkedin",
        "type": "post",
        "url": "https://www.linkedin.com/posts/jane-trail_outdoor-activity-7528369866056269822-abcd",
        "title": null,
        "text": "What we learned shipping 10,000 tents this season #outdoorgear 2",
        "created_at": "2026-11-17T08:14:06.415Z",
        "author": {
          "id": "jane-trail",
          "name": "Jane Trail",
          "avatar": "https://media.licdn.com/a.jpg"
        },
        "metrics": {
          "likes": 41,
          "comments": 6
        },
        "cover": null,
        "tags": [
          "outdoorgear"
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
    "endpoint": "linkedin.posts.search",
    "platform": "linkedin",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0afc70419fa17b4",
    "billing": {
      "charged": true,
      "amount": "0.004",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## LinkedIn的其他接口

- [LinkedIn 帖子详情](https://feedmcp.com/zh/apis/linkedin/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004
- [LinkedIn 个人资料](https://feedmcp.com/zh/apis/linkedin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004
- [LinkedIn 公司主页](https://feedmcp.com/zh/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004
- [LinkedIn 公司发的帖子](https://feedmcp.com/zh/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004
- [LinkedIn 广告搜索](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004
- [LinkedIn 广告详情](https://feedmcp.com/zh/apis/linkedin/ads/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.004
- [LinkedIn 视频字幕](https://feedmcp.com/zh/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### LinkedIn 帖子搜索接口多少钱？

成功调用一次 $0.004，空结果也算一次（搜索的空结果也是答案）。参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

个人用主页链接 /in/ 后面那一串，公司用 /company/ 后面那一串；帖子用帖子链接，或者帖子 ID（activity 后面的数字）。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `linkedin.posts.search`。

## 相关问题解答与指南

- [指南：多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：跨平台竞品广告监控指南：一套脚本盯 Meta、Google、LinkedIn 和 TikTok 广告库](https://feedmcp.com/zh/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 API 导出 Meta、Google、LinkedIn 和 TikTok 广告库素材？](https://feedmcp.com/zh/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [云服务器跑 youtube-transcript-api 被封 IP 了怎么办？](https://feedmcp.com/zh/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/linkedin/posts/search/](https://feedmcp.com/zh/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
