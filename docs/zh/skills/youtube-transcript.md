---
title: "YouTube 字幕与视频数据 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「YouTube 字幕与视频数据」Agent Skill：用户想要 YouTube 视频的字幕，或 YouTube 视频和频道的数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 6 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/youtube-transcript/"
---
# YouTube 字幕与视频数据（Agent Skill）

FeedMCP 的「YouTube 字幕与视频数据」Agent Skill：用户想要 YouTube 视频的字幕，或 YouTube 视频和频道的数据时，让 Claude、Codex、Cursor 等 AI 按步骤调用 6 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 把这个 YouTube 视频的字幕拿下来
- 总结一下这个 YouTube 视频讲了什么
- 这个频道最近的视频播放怎么样？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`youtube.videos.transcript.get`](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 视频字幕 | $0.006 |
| [`youtube.videos.get`](https://feedmcp.com/zh/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 视频详情 | $0.003 |
| [`youtube.videos.search`](https://feedmcp.com/zh/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 视频搜索 | $0.003 |
| [`youtube.videos.comments.list`](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 视频评论 | $0.003 |
| [`youtube.channels.get`](https://feedmcp.com/zh/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 频道资料 | $0.003 |
| [`youtube.channels.videos.list`](https://feedmcp.com/zh/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 频道的视频 | $0.003 |

## 做法

1. 把视频链接或 11 位 ID 传给字幕接口。
2. 需要的话拉视频详情拿标题、播放和发布时间。
3. 按要求总结、引用或翻译字幕。

## 安装

- SKILL.md：[/.well-known/agent-skills/youtube-transcript/SKILL.md](https://feedmcp.com/.well-known/agent-skills/youtube-transcript/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「YouTube 字幕与视频数据」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/youtube-transcript/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/youtube-transcript/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/youtube-transcript/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/youtube-transcript/](https://feedmcp.com/zh/skills/youtube-transcript/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
