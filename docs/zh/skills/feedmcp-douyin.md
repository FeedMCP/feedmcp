---
title: "抖音数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「抖音数据」Agent Skill：用户需要抖音的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 31 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-douyin/"
---
# 抖音数据（Agent Skill）

FeedMCP 的「抖音数据」Agent Skill：用户需要抖音的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 31 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 导出这个抖音博主的全部作品
- 这个达人的星图报价
- 这个词的抖音指数
- 在抖音商城搜保温杯，列出价格

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`douyin.videos.get`](https://feedmcp.com/zh/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音作品详情 | $0.003 |
| [`douyin.videos.comments.list`](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音作品评论 | $0.003 |
| [`douyin.users.get`](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号资料 | $0.003 |
| [`douyin.users.videos.list`](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号的作品 | $0.003 |
| [`douyin.trends.list`](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音热榜 | $0.003 |
| [`douyin.videos.search`](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音视频搜索 | $0.03 |
| [`douyin.videos.comments.replies.list`](https://feedmcp.com/zh/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音评论的回复 | $0.003 |
| [`douyin.users.search`](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号搜索 | $0.003 |
| [`douyin.xingtu.creators.lookup`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号换星图 ID | $0.003 |
| [`douyin.xingtu.creators.search`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人搜索 | $0.006 |
| [`douyin.xingtu.creators.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人资料 | $0.006 |
| [`douyin.xingtu.creators.rates.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人报价 | $0.06 |
| [`douyin.xingtu.creators.followers.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人粉丝画像 | $0.006 |
| [`douyin.xingtu.creators.audience.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人观众画像 | $0.006 |
| [`douyin.xingtu.creators.metrics`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人传播数据 | $0.006 |
| [`douyin.xingtu.creators.costs.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人性价比 | $0.01 |
| [`douyin.xingtu.creators.content_mix.get`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人内容分布 | $0.006 |
| [`douyin.xingtu.creators.videos.list`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图达人的作品 | $0.006 |
| [`douyin.xingtu.creators.similar.list`](https://feedmcp.com/zh/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图相似达人 | $0.003 |
| [`douyin.xingtu.videos.report.get`](https://feedmcp.com/zh/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 星图视频数据报告 | $0.006 |
| [`douyin.index.keywords.history`](https://feedmcp.com/zh/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数关键词指数 | $0.01 |
| [`douyin.index.keywords.related`](https://feedmcp.com/zh/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数关联词 | $0.003 |
| [`douyin.index.keywords.audience.get`](https://feedmcp.com/zh/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数关键词人群画像 | $0.003 |
| [`douyin.index.trends.list`](https://feedmcp.com/zh/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数实时热点 | $0.003 |
| [`douyin.index.videos.search`](https://feedmcp.com/zh/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数高指数视频 | $0.003 |
| [`douyin.index.creators.metrics`](https://feedmcp.com/zh/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数达人核心指标 | $0.003 |
| [`douyin.index.creators.audience.get`](https://feedmcp.com/zh/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数达人粉丝画像 | $0.003 |
| [`douyin.index.creators.videos.list`](https://feedmcp.com/zh/apis/douyin/index/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数达人热门视频 | $0.003 |
| [`douyin.users.history`](https://feedmcp.com/zh/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号每日数据 | $0.003 |
| [`douyin.shop.products.get`](https://feedmcp.com/zh/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音商品详情 | $0.025 |
| [`douyin.shop.products.search`](https://feedmcp.com/zh/apis/douyin/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音商品搜索 | $0.0124 |

## 做法

1. 先看用户给的是什么。作品 ID 是视频链接 /video/ 后面的数字；账号用主页链接 /user/ 后面的 sec_user_id，不是抖音号
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-douyin/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-douyin/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「抖音数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-douyin/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-douyin/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-douyin/](https://feedmcp.com/zh/skills/feedmcp-douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
