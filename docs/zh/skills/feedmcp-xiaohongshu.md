---
title: "小红书数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「小红书数据」Agent Skill：用户需要小红书的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 25 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-xiaohongshu/"
---
# 小红书数据（Agent Skill）

FeedMCP 的「小红书数据」Agent Skill：用户需要小红书的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 25 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在小红书搜一下这个关键词
- 这个小红书博主的蒲公英报价
- 这条笔记的评论都在说什么？
- 这个小红书商品的买家评价怎么样？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`xiaohongshu.notes.get`](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书笔记详情 | $0.03 |
| [`xiaohongshu.notes.comments.list`](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书笔记评论 | $0.03 |
| [`xiaohongshu.users.get`](https://feedmcp.com/zh/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书博主资料 | $0.03 |
| [`xiaohongshu.users.notes.list`](https://feedmcp.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书博主的笔记 | $0.03 |
| [`xiaohongshu.notes.search`](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书笔记搜索 | $0.04 |
| [`xiaohongshu.notes.comments.replies.list`](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书评论的回复 | $0.03 |
| [`xiaohongshu.users.search`](https://feedmcp.com/zh/apis/xiaohongshu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书账号搜索 | $0.03 |
| [`xiaohongshu.pgy.creators.search`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英博主搜索 | $0.06 |
| [`xiaohongshu.pgy.creators.get`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英博主资料 | $0.06 |
| [`xiaohongshu.pgy.creators.metrics`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英博主数据概览 | $0.06 |
| [`xiaohongshu.pgy.creators.performance`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/performance/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英博主笔记表现 | $0.06 |
| [`xiaohongshu.pgy.creators.costs.history`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英博主每日数据 | $0.06 |
| [`xiaohongshu.pgy.creators.followers.get`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英博主粉丝画像 | $0.06 |
| [`xiaohongshu.pgy.creators.followers.metrics`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英博主粉丝质量 | $0.06 |
| [`xiaohongshu.pgy.creators.followers.history`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英博主粉丝趋势 | $0.06 |
| [`xiaohongshu.pgy.creators.notes.list`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英博主笔记案例 | $0.06 |
| [`xiaohongshu.pgy.creators.similar.list`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英相似博主 | $0.06 |
| [`xiaohongshu.pgy.notes.get`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英笔记数据 | $0.06 |
| [`xiaohongshu.pgy.notes.trending`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/notes/trending/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英内容广场热门笔记 | $0.06 |
| [`xiaohongshu.pgy.keywords.metrics`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英关键词概览 | $0.06 |
| [`xiaohongshu.pgy.keywords.history`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英关键词每日指数 | $0.06 |
| [`xiaohongshu.pgy.keywords.related`](https://feedmcp.com/zh/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 蒲公英关键词关联词 | $0.06 |
| [`xiaohongshu.shop.products.search`](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书商品搜索 | $0.025 |
| [`xiaohongshu.shop.products.get`](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书商品详情 | $0.025 |
| [`xiaohongshu.shop.products.reviews.list`](https://feedmcp.com/zh/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书商品评价 | $0.0086 |

## 做法

1. 先看用户给的是什么。笔记 ID 是笔记链接 /explore/ 后面那一串；也可以直接传分享链接（xhslink.com）
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-xiaohongshu/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-xiaohongshu/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「小红书数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-xiaohongshu/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-xiaohongshu/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-xiaohongshu/](https://feedmcp.com/zh/skills/feedmcp-xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
