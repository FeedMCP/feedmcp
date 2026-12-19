---
title: "知乎数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「知乎数据」Agent Skill：用户需要知乎的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 10 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-zhihu/"
---
# 知乎数据（Agent Skill）

FeedMCP 的「知乎数据」Agent Skill：用户需要知乎的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 10 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 知乎上这个问题的高赞回答
- 搜一下知乎上关于这个品牌的讨论
- 知乎热榜现在是什么？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`zhihu.posts.search`](https://feedmcp.com/zh/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 知乎内容搜索 | $0.003 |
| [`zhihu.trends.list`](https://feedmcp.com/zh/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 知乎热榜 | $0.003 |
| [`zhihu.questions.get`](https://feedmcp.com/zh/apis/zhihu/questions/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 知乎问题详情 | $0.003 |
| [`zhihu.questions.answers.list`](https://feedmcp.com/zh/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 知乎问题下的回答 | $0.003 |
| [`zhihu.answers.get`](https://feedmcp.com/zh/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 知乎回答详情 | $0.003 |
| [`zhihu.answers.comments.list`](https://feedmcp.com/zh/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 知乎回答的评论 | $0.003 |
| [`zhihu.users.get`](https://feedmcp.com/zh/apis/zhihu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 知乎用户资料 | $0.003 |
| [`zhihu.users.answers.list`](https://feedmcp.com/zh/apis/zhihu/users/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 知乎用户的回答 | $0.003 |
| [`zhihu.comments.replies.list`](https://feedmcp.com/zh/apis/zhihu/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 知乎评论的回复 | $0.003 |
| [`zhihu.users.search`](https://feedmcp.com/zh/apis/zhihu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 知乎账号搜索 | $0.003 |

## 做法

1. 先看用户给的是什么。问题 ID 是链接 /question/ 后面的数字，回答 ID 是 /answer/ 后面的数字；用户用主页链接 /people/ 后面那一串
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-zhihu/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-zhihu/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「知乎数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-zhihu/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-zhihu/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-zhihu/](https://feedmcp.com/zh/skills/feedmcp-zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
