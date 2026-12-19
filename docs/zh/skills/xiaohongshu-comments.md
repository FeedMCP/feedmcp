---
title: "小红书评论 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「小红书评论」Agent Skill：用户给出小红书笔记链接，想要评论时，让 Claude、Codex、Cursor 等 AI 按步骤调用 2 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/xiaohongshu-comments/"
---
# 小红书评论（Agent Skill）

FeedMCP 的「小红书评论」Agent Skill：用户给出小红书笔记链接，想要评论时，让 Claude、Codex、Cursor 等 AI 按步骤调用 2 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 把这条小红书笔记的评论导出来
- 这条笔记下面大家在问什么？
- 小红书评论区有没有差评？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`xiaohongshu.notes.comments.list`](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书笔记评论 | $0.03 |
| [`xiaohongshu.notes.comments.replies.list`](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书评论的回复 | $0.03 |

## 做法

1. 把笔记链接（分享链接也可以）传给评论接口，用 cursor 翻页。
2. 回复多的评论再拉楼中楼。
3. 把提问、好评、槽点分组。

## 不写代码先试试

[免费在线工具 →](https://feedmcp.com/zh/tools/xiaohongshu-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 安装

- SKILL.md：[/.well-known/agent-skills/xiaohongshu-comments/SKILL.md](https://feedmcp.com/.well-known/agent-skills/xiaohongshu-comments/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「小红书评论」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/xiaohongshu-comments/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/xiaohongshu-comments/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/xiaohongshu-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/xiaohongshu-comments/](https://feedmcp.com/zh/skills/xiaohongshu-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
