---
title: "视频转文字 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「视频转文字」Agent Skill：用户想把视频里说的话变成文字、摘要或引用时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/video-transcripts/"
---
# 视频转文字（Agent Skill）

FeedMCP 的「视频转文字」Agent Skill：用户想把视频里说的话变成文字、摘要或引用时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 这个 YouTube 视频讲了什么？帮我出个摘要
- 把这条 TikTok 的口播转成文字
- 这个广告视频里说了哪些卖点？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`youtube.videos.transcript.get`](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 视频字幕 | $0.006 |
| [`tiktok.videos.transcript.get`](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 视频字幕 | $0.006 |
| [`instagram.posts.transcript.get`](https://feedmcp.com/zh/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 视频字幕 | $0.006 |
| [`x.posts.transcript.get`](https://feedmcp.com/zh/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 视频字幕 | $0.006 |
| [`linkedin.posts.transcript.get`](https://feedmcp.com/zh/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | LinkedIn 视频字幕 | $0.006 |
| [`reddit.posts.transcript.get`](https://feedmcp.com/zh/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Reddit 视频字幕 | $0.006 |
| [`facebook.posts.transcript.get`](https://feedmcp.com/zh/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Facebook 视频字幕 | $0.006 |
| [`meta.ads.transcript.get`](https://feedmcp.com/zh/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Meta 广告视频字幕 | $0.006 |

## 做法

1. 按视频所在平台选转文字接口，传入视频链接或 ID。
2. 没有返回文字说明视频没有语音或字幕，这次调用不收费。
3. 按用户要求做摘要、提取要点或引用、翻译。

## 安装

- SKILL.md：[/.well-known/agent-skills/video-transcripts/SKILL.md](https://feedmcp.com/.well-known/agent-skills/video-transcripts/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「视频转文字」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/video-transcripts/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/video-transcripts/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/video-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/video-transcripts/](https://feedmcp.com/zh/skills/video-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
