---
title: "YouTube数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「YouTube数据」Agent Skill：用户需要YouTube的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/feedmcp-youtube/"
---
# YouTube数据（Agent Skill）

FeedMCP 的「YouTube数据」Agent Skill：用户需要YouTube的公开数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 这个 YouTube 频道数据怎么样？
- 搜一下 YouTube 上的相关视频
- 把这个视频的评论和字幕拿下来

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`youtube.videos.search`](https://feedmcp.com/zh/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 视频搜索 | $0.003 |
| [`youtube.videos.get`](https://feedmcp.com/zh/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 视频详情 | $0.003 |
| [`youtube.videos.comments.list`](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 视频评论 | $0.003 |
| [`youtube.channels.get`](https://feedmcp.com/zh/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 频道资料 | $0.003 |
| [`youtube.channels.videos.list`](https://feedmcp.com/zh/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 频道的视频 | $0.003 |
| [`youtube.videos.comments.replies.list`](https://feedmcp.com/zh/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 评论的回复 | $0.003 |
| [`youtube.channels.search`](https://feedmcp.com/zh/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 频道搜索 | $0.003 |
| [`youtube.videos.transcript.get`](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 视频字幕 | $0.006 |

## 做法

1. 先看用户给的是什么。视频 ID 是链接里 v= 后面的 11 位字符；频道用 UC 开头的频道 ID（视频和搜索结果里的 author.id），暂不支持 @用户名
2. 从表里选和问题对应的接口；通过 MCP 时，用 `describe` 免费查看参数。
3. 列表类接口用返回的 cursor 翻页，够用就停。
4. 用结果里的数据和链接回答，并说明花了多少钱。

## 安装

- SKILL.md：[/.well-known/agent-skills/feedmcp-youtube/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-youtube/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「YouTube数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/feedmcp-youtube/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/feedmcp-youtube/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/feedmcp-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/feedmcp-youtube/](https://feedmcp.com/zh/skills/feedmcp-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
