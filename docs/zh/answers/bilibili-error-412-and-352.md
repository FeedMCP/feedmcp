---
title: "调 B 站接口报 -412 或 -352 风控怎么解决？ | FeedMCP"
description: "B 站的 -412（请求被拦截）和 -352（风控校验失败）通常由缺失 WBI 签名、云服务器 IP 被拉黑或无有效 buvid3/Cookie 引起。使用 FeedMCP 的 B 站接口 无需自己维护 WBI 算法、代理池或 Cookie，视频/评论/UP 主接口全部 $0.002/次（搜索 $0.003）"
canonical: "https://feedmcp.com/zh/answers/bilibili-error-412-and-352/"
---
[问题解答](../answers.md)


# 调 B 站接口报 -412 或 -352 风控怎么解决？

B 站的 **`-412`**（请求被拦截）和 **`-352`**（风控校验失败）通常由缺失 WBI 签名、云服务器 IP 被拉黑或无有效 `buvid3`/Cookie 引起。使用 **FeedMCP 的 B 站接口** 无需自己维护 WBI 算法、代理池或 Cookie，视频/评论/UP 主接口全部 **$0.002/次**（搜索 **$0.003**），失败不收费。

适合直接在 Cloudflare Workers、AWS、Vercel 或本地 AI Agent 里调用，不用担心海外/云服务器 IP 一请求就报 `-412`。详见 [B 站 API](https://feedmcp.com/zh/apis/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [B 站视频详情](https://feedmcp.com/zh/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `bilibili.videos.get` | $0.002 | 一个视频的标题、简介、封面、时长、UP 主，以及播放、点赞、投币、收藏、弹幕、评论数 |
| [B 站视频评论](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `bilibili.videos.comments.list` | $0.002 | 一个视频下的评论：内容、时间、评论者、点赞数和回复数，可翻页 |
| [B 站视频搜索](https://feedmcp.com/zh/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `bilibili.videos.search` | $0.003 | 按关键词搜视频，可按综合、最多播放、最新发布排序 |
| [B 站 UP 主的视频](https://feedmcp.com/zh/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `bilibili.users.videos.list` | $0.002 | 一个 UP 主发过的视频，从新到旧，可翻页 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 查一下这个 B 站 UP 主最近 10 个视频的播放量、弹幕和评论数

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/bilibili/videos/get" \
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

### 调 B 站接口报 -412 或 -352 风控怎么解决？

B 站的 **`-412`**（请求被拦截）和 **`-352`**（风控校验失败）通常由缺失 WBI 签名、云服务器 IP 被拉黑或无有效 `buvid3`/Cookie 引起。使用 **FeedMCP 的 B 站接口** 无需自己维护 WBI 算法、代理池或 Cookie，视频/评论/UP 主接口全部 **$0.002/次**（搜索 **$0.003**），失败不收费。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.002 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [TikHub 有远程 MCP 服务吗？怎么让 Claude 或 Cursor 用统一格式调用抖音、小红书和 X 接口？](https://feedmcp.com/zh/answers/tikhub-mcp-server-and-unified-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么让 AI 读取 B 站视频信息、评论、UP 主作品和热门榜？](https://feedmcp.com/zh/answers/can-ai-read-bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么批量导出 B 站视频评论区和楼中楼回复？](https://feedmcp.com/zh/answers/export-bilibili-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [MediaCrawler 频繁失效、要扫码登录怎么办？有什么稳定替代方案？](https://feedmcp.com/zh/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [小红书接口报 461 或提示缺少 xsec_token 怎么解决？](https://feedmcp.com/zh/answers/xiaohongshu-error-461-xsec-token/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [抖音接口的 a_bogus、msToken 是什么？sec_uid 怎么获取？](https://feedmcp.com/zh/answers/douyin-a-bogus-mstoken-sec-uid/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/bilibili-error-412-and-352/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
