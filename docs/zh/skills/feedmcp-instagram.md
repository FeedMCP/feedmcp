---
title: "Instagram数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「Instagram数据」Agent Skill：用户需要Instagram的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 9 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-instagram/"
---
# Instagram数据（Agent Skill）

FeedMCP 的「Instagram数据」Agent Skill：用户需要Instagram的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 9 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 看一下这个 Instagram 账号
- 这条 Instagram 帖子的评论
- 搜一下这个话题的 Reels

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`instagram.users.get`](https://feedmcp.com/zh/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 账号资料 | $0.003 |
| [`instagram.users.posts.list`](https://feedmcp.com/zh/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 账号的帖子 | $0.006 |
| [`instagram.posts.get`](https://feedmcp.com/zh/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 帖子详情 | $0.006 |
| [`instagram.posts.comments.list`](https://feedmcp.com/zh/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 帖子评论 | $0.006 |
| [`instagram.hashtags.posts.list`](https://feedmcp.com/zh/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 话题下的帖子 | $0.006 |
| [`instagram.reels.search`](https://feedmcp.com/zh/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram Reels 搜索 | $0.006 |
| [`instagram.posts.comments.replies.list`](https://feedmcp.com/zh/apis/instagram/posts/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 评论的回复 | $0.006 |
| [`instagram.users.search`](https://feedmcp.com/zh/apis/instagram/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 账号搜索 | $0.006 |
| [`instagram.posts.transcript.get`](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 视频字幕 | $0.006 |

## 做法

1. 先看用户给的是什么。帖子用链接 /p/ 或 /reel/ 后面的短码，也可以直接传链接；账号用用户名（不带 @）
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-instagram/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-instagram/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「Instagram数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-instagram/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-instagram/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-instagram/](https://feedmcp.com/zh/skills/feedmcp-instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
