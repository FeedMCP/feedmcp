---
title: "怎么批量导出 B 站视频评论区和楼中楼回复？ | FeedMCP"
description: "调用 FeedMCP 的 bilibili.videos.comments.list（$0.002/页）并按 page.next_cursor 翻页，即可稳定导出 B 站公开评论，不再遇到 -412 拦截；需要二级楼中楼时调 bilibili.videos.comments.replies.list（$0.0"
canonical: "https://feedmcp.com/zh/answers/export-bilibili-comments/"
---
[问题解答](../answers.md)


# 怎么批量导出 B 站视频评论区和楼中楼回复？

调用 FeedMCP 的 `bilibili.videos.comments.list`（**$0.002/页**）并按 `page.next_cursor` 翻页，即可稳定导出 B 站公开评论，不再遇到 `-412` 拦截；需要二级楼中楼时调 `bilibili.videos.comments.replies.list`（**$0.002/页**）。

支持用 BV 号直接请求，返回标准化评论对象（含评论文本、点赞数、回复数、发布时间与作者昵称），抓 200 条评论约只需 **$0.02**。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [B 站视频评论](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `bilibili.videos.comments.list` | $0.002 | 一个视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [B 站评论的回复](https://feedmcp.com/zh/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `bilibili.videos.comments.replies.list` | $0.002 | 一条B 站评论下面的回复（楼中楼）：内容、时间、回复者和点赞数，可往后翻页 |
| [B 站视频详情](https://feedmcp.com/zh/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `bilibili.videos.get` | $0.002 | 一个视频的标题、简介、封面、时长、UP 主，以及播放、点赞、投币、收藏、弹幕、评论数 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 帮我拉取这个 B 站视频的前 3 页热门评论，看看大家对这款产品的真实评价

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/bilibili/videos/comments/list" \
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

### 怎么批量导出 B 站视频评论区和楼中楼回复？

调用 FeedMCP 的 `bilibili.videos.comments.list`（**$0.002/页**）并按 `page.next_cursor` 翻页，即可稳定导出 B 站公开评论，不再遇到 `-412` 拦截；需要二级楼中楼时调 `bilibili.videos.comments.replies.list`（**$0.002/页**）。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.002 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [TikHub 有远程 MCP 服务吗？怎么让 Claude 或 Cursor 用统一格式调用抖音、小红书和 X 接口？](https://feedmcp.com/zh/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 AI 读取 B 站视频信息、评论、UP 主作品和热门榜？](https://feedmcp.com/zh/answers/can-ai-read-bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么批量导出小红书笔记评论（含楼中楼回复）成 CSV / Excel？](https://feedmcp.com/zh/answers/export-xiaohongshu-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么批量导出某个微信公众号的历史文章列表和正文？](https://feedmcp.com/zh/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [有能查微信公众号文章阅读数、点赞、在看和转发数的 API 吗？](https://feedmcp.com/zh/answers/get-wechat-article-reads-likes-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/export-bilibili-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
