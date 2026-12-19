---
title: "Instagram Reels 搜索 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「Instagram Reels 搜索」Agent Skill：用户想按关键词、话题标签或账号找 Instagram Reels 和帖子时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/instagram-reels-search/"
---
# Instagram Reels 搜索（Agent Skill）

FeedMCP 的「Instagram Reels 搜索」Agent Skill：用户想按关键词、话题标签或账号找 Instagram Reels 和帖子时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在 Instagram 搜一下这个关键词的 Reels
- 这个 Instagram 账号最近发了什么？
- 这个话题标签下的热门帖子

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`instagram.reels.search`](https://feedmcp.com/zh/apis/instagram/reels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram Reels 搜索 | $0.006 |
| [`instagram.hashtags.posts.list`](https://feedmcp.com/zh/apis/instagram/hashtags/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 话题下的帖子 | $0.006 |
| [`instagram.posts.get`](https://feedmcp.com/zh/apis/instagram/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 帖子详情 | $0.006 |
| [`instagram.posts.comments.list`](https://feedmcp.com/zh/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 帖子评论 | $0.006 |
| [`instagram.users.get`](https://feedmcp.com/zh/apis/instagram/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 账号资料 | $0.003 |
| [`instagram.users.posts.list`](https://feedmcp.com/zh/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 账号的帖子 | $0.006 |
| [`instagram.posts.transcript.get`](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 视频字幕 | $0.006 |

## 做法

1. 按关键词搜 Reels、列出话题标签下的帖子，或从账号开始。
2. 打开头部帖子看播放、点赞、评论。
3. 口播重要的 Reels 再转文字。

## 安装

- SKILL.md：[/.well-known/agent-skills/instagram-reels-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/instagram-reels-search/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「Instagram Reels 搜索」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/instagram-reels-search/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/instagram-reels-search/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/instagram-reels-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/instagram-reels-search/](https://feedmcp.com/zh/skills/instagram-reels-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
