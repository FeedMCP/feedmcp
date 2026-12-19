---
title: "快手视频搜索 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「快手视频搜索」Agent Skill：用户想按关键词搜快手视频，或看某个快手博主的作品时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/kuaishou-video-search/"
---
# 快手视频搜索（Agent Skill）

FeedMCP 的「快手视频搜索」Agent Skill：用户想按关键词搜快手视频，或看某个快手博主的作品时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在快手搜一下这个关键词的热门视频
- 快手上这个品类的带货视频
- 这个快手博主最近发了什么？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`kuaishou.videos.search`](https://feedmcp.com/zh/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手作品搜索 | $0.03 |
| [`kuaishou.videos.get`](https://feedmcp.com/zh/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手作品详情 | $0.003 |
| [`kuaishou.videos.comments.list`](https://feedmcp.com/zh/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手作品评论 | $0.003 |
| [`kuaishou.users.search`](https://feedmcp.com/zh/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手账号搜索 | $0.03 |
| [`kuaishou.users.get`](https://feedmcp.com/zh/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手账号资料 | $0.03 |
| [`kuaishou.users.videos.list`](https://feedmcp.com/zh/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手账号的作品 | $0.03 |
| [`kuaishou.trends.list`](https://feedmcp.com/zh/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手热榜 | $0.003 |

## 做法

1. 按关键词搜视频，或从博主开始。
2. 打开头部视频看数据，需要时拉评论。
3. 总结表现最好的视频的共同点。

## 安装

- SKILL.md：[/.well-known/agent-skills/kuaishou-video-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/kuaishou-video-search/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「快手视频搜索」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/kuaishou-video-search/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/kuaishou-video-search/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/kuaishou-video-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/kuaishou-video-search/](https://feedmcp.com/zh/skills/kuaishou-video-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
