---
title: "B 站数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「B 站数据」Agent Skill：用户需要B 站的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-bilibili/"
---
# B 站数据（Agent Skill）

FeedMCP 的「B 站数据」Agent Skill：用户需要B 站的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在 B 站搜这个产品的测评
- 这个 UP 主的数据
- 这个视频的评论

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`bilibili.videos.get`](https://feedmcp.com/zh/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站视频详情 | $0.003 |
| [`bilibili.videos.comments.list`](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站视频评论 | $0.003 |
| [`bilibili.users.get`](https://feedmcp.com/zh/apis/bilibili/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站 UP 主资料 | $0.003 |
| [`bilibili.users.videos.list`](https://feedmcp.com/zh/apis/bilibili/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站 UP 主的视频 | $0.003 |
| [`bilibili.videos.search`](https://feedmcp.com/zh/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站视频搜索 | $0.003 |
| [`bilibili.trends.list`](https://feedmcp.com/zh/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站热搜 | $0.003 |
| [`bilibili.videos.comments.replies.list`](https://feedmcp.com/zh/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站评论的回复 | $0.003 |
| [`bilibili.users.search`](https://feedmcp.com/zh/apis/bilibili/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站账号搜索 | $0.003 |

## 做法

1. 先看用户给的是什么。视频用 BV 号（BV 开头）；用户用 UID（空间链接 space.bilibili.com/ 后面的数字）
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-bilibili/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-bilibili/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「B 站数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-bilibili/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-bilibili/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-bilibili/](https://feedmcp.com/zh/skills/feedmcp-bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
