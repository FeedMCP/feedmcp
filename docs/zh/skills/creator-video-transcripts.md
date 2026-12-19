---
title: "博主口播合集 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「博主口播合集」Agent Skill：用户想要一个博主最近多条视频的口播内容时，让 Claude、Codex、Cursor 等 AI 按步骤调用 6 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/creator-video-transcripts/"
---
# 博主口播合集（Agent Skill）

FeedMCP 的「博主口播合集」Agent Skill：用户想要一个博主最近多条视频的口播内容时，让 Claude、Codex、Cursor 等 AI 按步骤调用 6 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 这个 YouTube 博主最近 10 条视频都讲了什么？
- 把这个 TikTok 达人的口播整理成文档
- 这个博主反复强调的观点是什么？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`youtube.channels.videos.list`](https://feedmcp.com/zh/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 频道的视频 | $0.003 |
| [`tiktok.users.videos.list`](https://feedmcp.com/zh/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 账号的视频 | $0.003 |
| [`instagram.users.posts.list`](https://feedmcp.com/zh/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 账号的帖子 | $0.006 |
| [`youtube.videos.transcript.get`](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 视频字幕 | $0.006 |
| [`tiktok.videos.transcript.get`](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 视频字幕 | $0.006 |
| [`instagram.posts.transcript.get`](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 视频字幕 | $0.006 |

## 做法

1. 列出博主最近的视频，按用户要求的条数挑选。
2. 逐条拉文字稿，没有文字的跳过（不收费）。
3. 合并成一份带标题和日期的文档，再总结反复出现的主题。

## 安装

- SKILL.md：[/.well-known/agent-skills/creator-video-transcripts/SKILL.md](https://feedmcp.com/.well-known/agent-skills/creator-video-transcripts/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「博主口播合集」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/creator-video-transcripts/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/creator-video-transcripts/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/creator-video-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/creator-video-transcripts/](https://feedmcp.com/zh/skills/creator-video-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
