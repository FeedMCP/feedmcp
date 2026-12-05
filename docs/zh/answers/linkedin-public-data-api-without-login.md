---
title: "不需要 LinkedIn 登录或高价企业授权，怎么通过 API 获取公开帖子、公司页和广告？ | FeedMCP"
description: "FeedMCP 提供 8 个 LinkedIn 公开数据接口（失败免费）：帖子搜索、单条帖子、公开个人资料、公司主页、公司动态帖子以及 LinkedIn 广告库搜索与详情均为 $0.004/次，视频字幕 $0.006/次，无需 LinkedIn 账号、Cookie 或浏览器插件。"
canonical: "https://feedmcp.com/zh/answers/linkedin-public-data-api-without-login/"
---
[问题解答](../answers.md)


# 不需要 LinkedIn 登录或高价企业授权，怎么通过 API 获取公开帖子、公司页和广告？

**FeedMCP 提供 8 个 LinkedIn 公开数据接口**（失败免费）：帖子搜索、单条帖子、公开个人资料、公司主页、公司动态帖子以及 **LinkedIn 广告库搜索与详情**均为 **$0.004/次**，视频字幕 **$0.006/次**，无需 LinkedIn 账号、Cookie 或浏览器插件。

非常适合 B2B 出海 SaaS 团队监测竞品公司动态、分析决策层热门内容和追踪竞品 LinkedIn 投放素材。详见 [LinkedIn API 页面](https://feedmcp.com/zh/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)。

## 用到的接口与价格

| 接口 | ID | 单价 | 用途 |
| --- | --- | --- | --- |
| [LinkedIn 帖子搜索](https://feedmcp.com/zh/apis/linkedin/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `linkedin.posts.search` | $0.004 | 按关键词找公开帖子，带作者、时间、点赞和评论数；结果来自搜索引擎收录的 LinkedIn 页面 |
| [LinkedIn 公司主页](https://feedmcp.com/zh/apis/linkedin/companies/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `linkedin.companies.get` | $0.004 | 公司的介绍、行业、规模、总部、官网、关注人数和员工数 |
| [LinkedIn 公司发的帖子](https://feedmcp.com/zh/apis/linkedin/companies/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `linkedin.companies.posts.list` | $0.004 | 公司主页最近发的帖子：正文、时间和链接，每页 10 条，可往后翻页 |
| [LinkedIn 广告搜索](https://feedmcp.com/zh/apis/linkedin/ads/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers) | `linkedin.ads.search` | $0.004 | 按关键词或公司搜 LinkedIn 广告库：广告主、文案、标题、图片视频、广告类型和出资方，每页 24 条；可按国家筛选 |

所有接口按次付费，失败不收费；调用前可用 `GET https://api.feedmcp.com/v1/catalog/prices` 免费核对最新价格，或传 `X-Max-Price` 限定单次最高花费。

## 怎么操作

### 方式一：装进 AI（MCP）直接对话

1. 到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)注册账号（送 $0.10 试用额度，不用绑卡）并新建一把带花费上限的 API Key。
2. 按 [MCP 安装页](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)或[客户端接入指南](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)将 `https://api.feedmcp.com/mcp` 添加到 Claude、Cursor、Codex 或 Cherry Studio。
3. 直接对 AI 说：

> 查一下这家公司 LinkedIn 主页最近 5 条动态，以及它在 LinkedIn 广告库里正在投的广告

### 方式二：直接用 HTTP API 调用

```bash
curl "https://api.feedmcp.com/v1/linkedin/posts/search" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  -H "X-Max-Price: 0.004"
```

## 关键规则一览

| 项目 | 说明 |
| --- | --- |
| 起步价 | $0.004 起（按次付费，无月费） |
| 失败扣费 | 不收费（`charged: false`） |
| 预算控制 | 单 Key 花费上限 + `X-Max-Price` + `Idempotency-Key` |
| 数据范围 | 仅公开数据，无需平台账号登录 |
| 接入方式 | 远程 MCP (`Streamable HTTP`) + REST API + OpenAPI |

## 常见问题

### 不需要 LinkedIn 登录或高价企业授权，怎么通过 API 获取公开帖子、公司页和广告？

**FeedMCP 提供 8 个 LinkedIn 公开数据接口**（失败免费）：帖子搜索、单条帖子、公开个人资料、公司主页、公司动态帖子以及 **LinkedIn 广告库搜索与详情**均为 **$0.004/次**，视频字幕 **$0.006/次**，无需 LinkedIn 账号、Cookie 或浏览器插件。

### 调用这些接口需要多少钱？失败扣费吗？

本页相关接口每次 $0.004 起，无月费订阅，余额不过期；参数错误、超时、平台报错或对象不存在均不扣费。新用户注册送 $0.10 试用额度，无需绑卡。

### 需要我自己的平台账号或 Cookie 吗？

不需要。FeedMCP 只读取公开数据，调用不经过你的个人账号，不存在封号风险。

## 相关问题

- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [怎么用 API 导出 Meta、Google、LinkedIn 和 TikTok 广告库素材？](https://feedmcp.com/zh/answers/export-meta-and-tiktok-ad-library/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [MediaCrawler 频繁失效、要扫码登录怎么办？有什么稳定替代方案？](https://feedmcp.com/zh/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [小红书接口报 461 或提示缺少 xsec_token 怎么解决？](https://feedmcp.com/zh/answers/xiaohongshu-error-461-xsec-token/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [抖音接口的 a_bogus、msToken 是什么？sec_uid 怎么获取？](https://feedmcp.com/zh/answers/douyin-a-bogus-mstoken-sec-uid/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)
- [wewe-rss / we-mp-rss 经常失效或小号被封，有什么稳定的公众号数据替代方案？](https://feedmcp.com/zh/answers/wewe-rss-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers)

---

网页版: https://feedmcp.com/zh/answers/linkedin-public-data-api-without-login/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-answers
