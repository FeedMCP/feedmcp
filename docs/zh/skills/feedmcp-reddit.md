---
title: "Reddit数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「Reddit数据」Agent Skill：用户需要Reddit的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 6 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-reddit/"
---
# Reddit数据（Agent Skill）

FeedMCP 的「Reddit数据」Agent Skill：用户需要Reddit的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 6 个接口拿到真实数据。失败不收费。

## 用户会这样问

- Reddit 上大家怎么评价这个产品？
- 这个 subreddit 最近的热门帖子
- 把这个 Reddit 帖子的评论整理一下

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`reddit.posts.search`](https://feedmcp.com/zh/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Reddit 帖子搜索 | $0.006 |
| [`reddit.subreddits.posts.list`](https://feedmcp.com/zh/apis/reddit/subreddits/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Reddit 版块的帖子 | $0.006 |
| [`reddit.posts.get`](https://feedmcp.com/zh/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Reddit 帖子详情 | $0.006 |
| [`reddit.posts.comments.list`](https://feedmcp.com/zh/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Reddit 帖子的评论 | $0.006 |
| [`reddit.subreddits.get`](https://feedmcp.com/zh/apis/reddit/subreddits/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Reddit 版块资料 | $0.006 |
| [`reddit.posts.transcript.get`](https://feedmcp.com/zh/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Reddit 视频字幕 | $0.006 |

## 做法

1. 先看用户给的是什么。版块用 r/ 后面的名字（不带 r/）；帖子用帖子链接，或者链接 /comments/ 后面那串短 ID
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-reddit/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-reddit/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「Reddit数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-reddit/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-reddit/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-reddit/](https://feedmcp.com/zh/skills/feedmcp-reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
