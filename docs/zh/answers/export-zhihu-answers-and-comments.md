---
title: "怎么批量导出知乎某个问题下的高赞回答和评论？ | FeedMCP"
description: "调用 FeedMCP 的 zhihu.questions.answers.list（$0.002/页）按问题 ID 翻页拉取回答正文和赞同数；若需继续读读者评论，调用 zhihu.answers.comments.list（$0.002/页），不需要知乎登录态或 x-zse-96 签名。"
canonical: "https://feedmcp.com/zh/answers/export-zhihu-answers-and-comments/"
---
[问题解答](../answers.md)


# 怎么批量导出知乎某个问题下的高赞回答和评论？

调用 FeedMCP 的 `zhihu.questions.answers.list`（**$0.002/页**）按问题 ID 翻页拉取回答正文和赞同数；若需继续读读者评论，调用 `zhihu.answers.comments.list`（**$0.002/页**），不需要知乎登录态或 `x-zse-96` 签名。

还可以用 `zhihu.posts.search`（**$0.002/页**）先按品牌或品类词搜索相关问题，一次性沉淀行业深度评测语料。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [知乎问题下的回答](https://feedmcp.com/zh/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `zhihu.questions.answers.list` | $0.002 | 一个问题下的回答：全文、作者、赞同、评论和收藏数，可按默认或时间排序 |
| [知乎回答详情](https://feedmcp.com/zh/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `zhihu.answers.get` | $0.002 | 一个回答的全文、作者、所属问题、发布和更新时间 |
| [知乎回答的评论](https://feedmcp.com/zh/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `zhihu.answers.comments.list` | $0.002 | 一个回答下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [知乎内容搜索](https://feedmcp.com/zh/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `zhihu.posts.search` | $0.002 | 按关键词搜知乎的回答和文章，带赞同和评论数 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 拉取这个知乎问题下赞同最高的前 10 个回答，提炼大家的选购标准和避坑点

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/zhihu/questions/answers/list" \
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

### 怎么批量导出知乎某个问题下的高赞回答和评论？

调用 FeedMCP 的 `zhihu.questions.answers.list`（**$0.002/页**）按问题 ID 翻页拉取回答正文和赞同数；若需继续读读者评论，调用 `zhihu.answers.comments.list`（**$0.002/页**），不需要知乎登录态或 `x-zse-96` 签名。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.002 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 AI 同时读取知乎问答、热榜和微博热搜、评论？](https://feedmcp.com/zh/answers/can-ai-read-zhihu-and-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么批量导出小红书笔记评论（含楼中楼回复）成 CSV / Excel？](https://feedmcp.com/zh/answers/export-xiaohongshu-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么批量导出某个微信公众号的历史文章列表和正文？](https://feedmcp.com/zh/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [有能查微信公众号文章阅读数、点赞、在看和转发数的 API 吗？](https://feedmcp.com/zh/answers/get-wechat-article-reads-likes-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么低成本导出抖音视频评论区数据做用户反馈分析？](https://feedmcp.com/zh/answers/export-douyin-comments-csv/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/export-zhihu-answers-and-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
