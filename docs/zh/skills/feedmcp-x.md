---
title: "X（Twitter）数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「X（Twitter）数据」Agent Skill：用户需要X（Twitter）的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 21 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-x/"
---
# X（Twitter）数据（Agent Skill）

FeedMCP 的「X（Twitter）数据」Agent Skill：用户需要X（Twitter）的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 21 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 搜一下 X 上关于这个话题的帖子
- 这个 X 账号的粉丝和最近帖子
- 这条推文的回复和转发

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`x.posts.search`](https://feedmcp.com/zh/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 帖子搜索 | $0.01 |
| [`x.posts.get`](https://feedmcp.com/zh/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 帖子详情 | $0.003 |
| [`x.posts.replies.list`](https://feedmcp.com/zh/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 帖子的回复 | $0.003 |
| [`x.users.get`](https://feedmcp.com/zh/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 账号资料 | $0.003 |
| [`x.users.posts.list`](https://feedmcp.com/zh/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 账号的帖子 | $0.003 |
| [`x.trends.list`](https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 热门趋势 | $0.01 |
| [`x.users.followers.list`](https://feedmcp.com/zh/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 账号的粉丝 | $0.003 |
| [`x.users.following.list`](https://feedmcp.com/zh/apis/x/users/following/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 账号的关注 | $0.003 |
| [`x.posts.retweeters.list`](https://feedmcp.com/zh/apis/x/posts/retweeters/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 帖子的转发者 | $0.003 |
| [`x.communities.get`](https://feedmcp.com/zh/apis/x/communities/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 社区资料 | $0.003 |
| [`x.communities.members.list`](https://feedmcp.com/zh/apis/x/communities/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 社区成员 | $0.003 |
| [`x.communities.posts.list`](https://feedmcp.com/zh/apis/x/communities/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 社区的帖子 | $0.003 |
| [`x.lists.posts.list`](https://feedmcp.com/zh/apis/x/lists/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 列表的帖子 | $0.003 |
| [`x.lists.members.list`](https://feedmcp.com/zh/apis/x/lists/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 列表的成员 | $0.003 |
| [`x.lists.followers.list`](https://feedmcp.com/zh/apis/x/lists/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 列表的关注者 | $0.003 |
| [`x.posts.quotes.list`](https://feedmcp.com/zh/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 帖子的引用 | $0.01 |
| [`x.users.mentions.list`](https://feedmcp.com/zh/apis/x/users/mentions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 账号被提及 | $0.01 |
| [`x.posts.thread.list`](https://feedmcp.com/zh/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 对话串 | $0.025 |
| [`x.posts.article.get`](https://feedmcp.com/zh/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 长文 | $0.003 |
| [`x.users.search`](https://feedmcp.com/zh/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 账号搜索 | $0.012 |
| [`x.posts.transcript.get`](https://feedmcp.com/zh/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 视频字幕 | $0.006 |

## 做法

1. 先看用户给的是什么。帖子 ID 是链接 /status/ 后面的数字；账号用用户名（@ 后面那一串，不带 @）
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-x/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-x/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「X（Twitter）数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-x/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-x/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-x/](https://feedmcp.com/zh/skills/feedmcp-x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
