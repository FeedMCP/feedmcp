---
title: "快手数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「快手数据」Agent Skill：用户需要快手的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 9 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-kuaishou/"
---
# 快手数据（Agent Skill）

FeedMCP 的「快手数据」Agent Skill：用户需要快手的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 9 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在快手搜一下这个关键词
- 这个快手博主最近的作品
- 快手热榜现在是什么？
- 快手上现在什么商品卖得最好？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`kuaishou.videos.search`](https://feedmcp.com/zh/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手作品搜索 | $0.03 |
| [`kuaishou.videos.get`](https://feedmcp.com/zh/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手作品详情 | $0.003 |
| [`kuaishou.videos.comments.list`](https://feedmcp.com/zh/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手作品评论 | $0.003 |
| [`kuaishou.users.get`](https://feedmcp.com/zh/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手账号资料 | $0.03 |
| [`kuaishou.users.videos.list`](https://feedmcp.com/zh/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手账号的作品 | $0.03 |
| [`kuaishou.trends.list`](https://feedmcp.com/zh/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手热榜 | $0.003 |
| [`kuaishou.shop.bestsellers.list`](https://feedmcp.com/zh/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手带货榜 | $0.003 |
| [`kuaishou.videos.comments.replies.list`](https://feedmcp.com/zh/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手评论的回复 | $0.003 |
| [`kuaishou.users.search`](https://feedmcp.com/zh/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手账号搜索 | $0.03 |

## 做法

1. 先看用户给的是什么。作品 ID 是分享链接里 photoId= 后面那串（3x 开头）；账号用数字用户 ID（作品作者里的 id）
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-kuaishou/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-kuaishou/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「快手数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-kuaishou/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-kuaishou/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-kuaishou/](https://feedmcp.com/zh/skills/feedmcp-kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
