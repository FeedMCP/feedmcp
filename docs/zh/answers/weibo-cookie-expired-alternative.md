---
title: "微博爬虫 Cookie（SUB）老是过期、搜不到实时内容怎么办？ | FeedMCP"
description: "微博网页端和移动端接口强依赖频繁失效的 SUB 登录 Cookie。FeedMCP 提供 8 个免 Cookie 的微博公开数据接口：热搜榜、单条微博、评论、楼中楼、博主资料和博主微博均为 $0.002/次，实时关键词搜索 $0.003/次，失败不收费。"
canonical: "https://feedmcp.com/zh/answers/weibo-cookie-expired-alternative/"
---
[问题解答](../answers.md)


# 微博爬虫 Cookie（SUB）老是过期、搜不到实时内容怎么办？

微博网页端和移动端接口强依赖频繁失效的 `SUB` 登录 Cookie。**FeedMCP 提供 8 个免 Cookie 的微博公开数据接口**：热搜榜、单条微博、评论、楼中楼、博主资料和博主微博均为 **$0.002/次**，实时关键词搜索 **$0.003/次**，失败不收费。

适合品牌公关舆情监测、热搜归档和 AI 自动热点选题。详见 [微博 API 页面](https://feedmcp.com/zh/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [微博热搜榜](https://feedmcp.com/zh/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `weibo.trends.list` | $0.002 | 微博热搜榜此刻的前 50 条：排名、热度和标签，可按实时、社会、文娱、科技、生活、体育、游戏分类看 |
| [微博实时搜索](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `weibo.posts.search` | $0.003 | 按关键词搜最新的微博，可翻页 |
| [微博评论](https://feedmcp.com/zh/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `weibo.posts.comments.list` | $0.002 | 一条微博下的评论：内容、时间、评论者、点赞数，可翻页 |
| [微博用户发的微博](https://feedmcp.com/zh/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `weibo.users.posts.list` | $0.002 | 一个用户发过的微博，从新到旧，可翻页 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 搜一下微博上今天关于「某品牌」的实时讨论和热门评论，判断正负面情绪

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/weibo/trends/list" \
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

### 微博爬虫 Cookie（SUB）老是过期、搜不到实时内容怎么办？

微博网页端和移动端接口强依赖频繁失效的 `SUB` 登录 Cookie。**FeedMCP 提供 8 个免 Cookie 的微博公开数据接口**：热搜榜、单条微博、评论、楼中楼、博主资料和博主微博均为 **$0.002/次**，实时关键词搜索 **$0.003/次**，失败不收费。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.002 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [TikHub 有远程 MCP 服务吗？怎么让 Claude 或 Cursor 用统一格式调用抖音、小红书和 X 接口？](https://feedmcp.com/zh/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 AI 同时读取知乎问答、热榜和微博热搜、评论？](https://feedmcp.com/zh/answers/can-ai-read-zhihu-and-weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [MediaCrawler 频繁失效、要扫码登录怎么办？有什么稳定替代方案？](https://feedmcp.com/zh/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [小红书接口报 461 或提示缺少 xsec_token 怎么解决？](https://feedmcp.com/zh/answers/xiaohongshu-error-461-xsec-token/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [抖音接口的 a_bogus、msToken 是什么？sec_uid 怎么获取？](https://feedmcp.com/zh/answers/douyin-a-bogus-mstoken-sec-uid/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [wewe-rss / we-mp-rss 经常失效或小号被封，有什么稳定的公众号数据替代方案？](https://feedmcp.com/zh/answers/wewe-rss-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/weibo-cookie-expired-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
