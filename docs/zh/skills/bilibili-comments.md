---
title: "B站评论 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「B站评论」Agent Skill：用户给出 B 站视频（BV 号或链接），想要评论时，让 Claude、Codex、Cursor 等 AI 按步骤调用 2 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/bilibili-comments/"
---
# B站评论（Agent Skill）

FeedMCP 的「B站评论」Agent Skill：用户给出 B 站视频（BV 号或链接），想要评论时，让 Claude、Codex、Cursor 等 AI 按步骤调用 2 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 把这个 B 站视频的评论导出来
- B 站评论区对这个产品怎么评价？
- 这条视频下面热评都说了什么？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`bilibili.videos.comments.list`](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站视频评论 | $0.003 |
| [`bilibili.videos.comments.replies.list`](https://feedmcp.com/zh/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站评论的回复 | $0.003 |

## 做法

1. 把 BV 号或链接传给评论接口，用 cursor 翻页。
2. 点赞最多的评论再拉楼中楼。
3. 把观点分组，引用热评原话。

## 不写代码先试试

[免费在线工具 →](https://feedmcp.com/zh/tools/bilibili-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 安装

- SKILL.md：[/.well-known/agent-skills/bilibili-comments/SKILL.md](https://feedmcp.com/.well-known/agent-skills/bilibili-comments/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「B站评论」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/bilibili-comments/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/bilibili-comments/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/bilibili-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/bilibili-comments/](https://feedmcp.com/zh/skills/bilibili-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
