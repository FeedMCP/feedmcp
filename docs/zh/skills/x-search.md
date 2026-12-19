---
title: "X（Twitter）帖子搜索 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「X（Twitter）帖子搜索」Agent Skill：用户想按关键词搜 X 帖子、看账号的帖子或某条帖子的回复时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/x-search/"
---
# X（Twitter）帖子搜索（Agent Skill）

FeedMCP 的「X（Twitter）帖子搜索」Agent Skill：用户想按关键词搜 X 帖子、看账号的帖子或某条帖子的回复时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在 X 上搜一下大家对这个产品的评价
- 这个 X 账号最近发了什么？
- 这条推文下面的回复都在说什么？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`x.posts.search`](https://feedmcp.com/zh/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 帖子搜索 | $0.01 |
| [`x.posts.get`](https://feedmcp.com/zh/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 帖子详情 | $0.003 |
| [`x.posts.replies.list`](https://feedmcp.com/zh/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 帖子的回复 | $0.003 |
| [`x.posts.quotes.list`](https://feedmcp.com/zh/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 帖子的引用 | $0.01 |
| [`x.users.get`](https://feedmcp.com/zh/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 账号资料 | $0.003 |
| [`x.users.posts.list`](https://feedmcp.com/zh/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 账号的帖子 | $0.003 |
| [`x.trends.list`](https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 热门趋势 | $0.01 |

## 做法

1. 用关键词搜帖子（支持 X 搜索语法），或从账号开始。
2. 打开互动最高的帖子，拉回复和引用。
3. 总结主要观点和带动讨论的账号。

## 安装

- SKILL.md：[/.well-known/agent-skills/x-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/x-search/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「X（Twitter）帖子搜索」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/x-search/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/x-search/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/x-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/x-search/](https://feedmcp.com/zh/skills/x-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
