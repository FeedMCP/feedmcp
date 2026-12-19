---
title: "微博搜索与热搜 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「微博搜索与热搜」Agent Skill：用户想按关键词搜微博、看微博热搜，或看某个博主的微博时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/weibo-search/"
---
# 微博搜索与热搜（Agent Skill）

FeedMCP 的「微博搜索与热搜」Agent Skill：用户想按关键词搜微博、看微博热搜，或看某个博主的微博时，让 Claude、Codex、Cursor 等 AI 按步骤调用 7 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 微博上关于这件事大家怎么说？
- 现在微博热搜前十是什么？
- 这个博主最近发了哪些微博？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`weibo.posts.search`](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博实时搜索 | $0.003 |
| [`weibo.trends.list`](https://feedmcp.com/zh/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博热搜榜 | $0.003 |
| [`weibo.posts.get`](https://feedmcp.com/zh/apis/weibo/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 单条微博 | $0.003 |
| [`weibo.posts.comments.list`](https://feedmcp.com/zh/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博评论 | $0.003 |
| [`weibo.users.search`](https://feedmcp.com/zh/apis/weibo/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博账号搜索 | $0.003 |
| [`weibo.users.get`](https://feedmcp.com/zh/apis/weibo/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博用户资料 | $0.003 |
| [`weibo.users.posts.list`](https://feedmcp.com/zh/apis/weibo/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博用户发的微博 | $0.003 |

## 做法

1. 按关键词搜微博，或拉热搜榜。
2. 打开转发最多的几条，拉评论看反应。
3. 总结主要观点和带节奏的账号。

## 不写代码先试试

[免费在线工具 →](https://feedmcp.com/zh/tools/hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 安装

- SKILL.md：[/.well-known/agent-skills/weibo-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/weibo-search/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「微博搜索与热搜」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/weibo-search/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/weibo-search/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/weibo-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/weibo-search/](https://feedmcp.com/zh/skills/weibo-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
