---
title: "怎么导出 Instagram 公开账号的历史帖子和评论数据？ | FeedMCP"
description: "先用 instagram.users.get（$0.002）确认公开账号信息，再调用 instagram.users.posts.list（$0.003/页）拉取帖子列表，最后对重点帖子调 instagram.posts.comments.list（$0.003/页）导出评论，全程无需 Instagram 登"
canonical: "https://feedmcp.com/zh/answers/export-instagram-posts-and-comments/"
---
[问题解答](../answers.md)


# 怎么导出 Instagram 公开账号的历史帖子和评论数据？

先用 `instagram.users.get`（**$0.002**）确认公开账号信息，再调用 `instagram.users.posts.list`（**$0.003/页**）拉取帖子列表，最后对重点帖子调 `instagram.posts.comments.list`（**$0.003/页**）导出评论，全程无需 Instagram 登录或第三方浏览器插件。

支持同步拉取标签页帖子（`instagram.hashtags.posts.list`）和 Reels 搜索（`instagram.reels.search`），方便海外品牌追踪 UGC 晒单。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [Instagram 账号资料](https://feedmcp.com/zh/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `instagram.users.get` | $0.002 | 账号的名字、用户名、简介、头像、外链、认证，以及粉丝和关注数 |
| [Instagram 账号的帖子](https://feedmcp.com/zh/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `instagram.users.posts.list` | $0.003 | 一个账号发过的帖子和 Reels，从新到旧，可翻页 |
| [Instagram 帖子评论](https://feedmcp.com/zh/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `instagram.posts.comments.list` | $0.003 | 一个帖子下的评论：内容、时间、评论者、点赞数和回复数，可按最新或热门排序 |
| [Instagram 话题下的帖子](https://feedmcp.com/zh/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `instagram.hashtags.posts.list` | $0.003 | 一个话题标签下的热门或最新帖子，可翻页 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 导出这个 Instagram 品牌账号最近一页帖子的数据（点赞、评论、发布时间）并计算平均互动

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/instagram/users/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.002"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.002 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 怎么导出 Instagram 公开账号的历史帖子和评论数据？

先用 `instagram.users.get`（**$0.002**）确认公开账号信息，再调用 `instagram.users.posts.list`（**$0.003/页**）拉取帖子列表，最后对重点帖子调 `instagram.posts.comments.list`（**$0.003/页**）导出评论，全程无需 Instagram 登录或第三方浏览器插件。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.002 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [不需要 Instagram 账号登录，怎么让 AI 读取 Instagram 帖子、Reels 和评论？](https://feedmcp.com/zh/answers/can-ai-read-instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么批量导出小红书笔记评论（含楼中楼回复）成 CSV / Excel？](https://feedmcp.com/zh/answers/export-xiaohongshu-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么批量导出某个微信公众号的历史文章列表和正文？](https://feedmcp.com/zh/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [有能查微信公众号文章阅读数、点赞、在看和转发数的 API 吗？](https://feedmcp.com/zh/answers/get-wechat-article-reads-likes-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么低成本导出抖音视频评论区数据做用户反馈分析？](https://feedmcp.com/zh/answers/export-douyin-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/export-instagram-posts-and-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
