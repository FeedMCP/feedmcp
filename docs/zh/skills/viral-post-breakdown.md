---
title: "爆款拆解 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「爆款拆解」Agent Skill：用户给出一条表现很好的内容，想知道它为什么火时，让 Claude、Codex、Cursor 等 AI 按步骤调用 12 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/viral-post-breakdown/"
---
# 爆款拆解（Agent Skill）

FeedMCP 的「爆款拆解」Agent Skill：用户给出一条表现很好的内容，想知道它为什么火时，让 Claude、Codex、Cursor 等 AI 按步骤调用 12 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 这条视频为什么会火？
- 拆解一下这篇爆文的标题和结构
- 这条笔记爆了，我们能借鉴什么？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`douyin.videos.get`](https://feedmcp.com/zh/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音作品详情 | $0.003 |
| [`xiaohongshu.notes.get`](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书笔记详情 | $0.03 |
| [`wechat_mp.articles.get`](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号文章全文 | $0.03 |
| [`wechat_mp.articles.stats`](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号文章阅读数和互动 | $0.03 |
| [`bilibili.videos.get`](https://feedmcp.com/zh/apis/bilibili/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站视频详情 | $0.003 |
| [`tiktok.videos.get`](https://feedmcp.com/zh/apis/tiktok/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 视频详情 | $0.003 |
| [`youtube.videos.get`](https://feedmcp.com/zh/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 视频详情 | $0.003 |
| [`douyin.videos.comments.list`](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音作品评论 | $0.003 |
| [`xiaohongshu.notes.comments.list`](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书笔记评论 | $0.03 |
| [`douyin.users.videos.list`](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音账号的作品 | $0.003 |
| [`youtube.videos.transcript.get`](https://feedmcp.com/zh/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 视频字幕 | $0.006 |
| [`tiktok.videos.transcript.get`](https://feedmcp.com/zh/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 视频字幕 | $0.006 |

## 做法

1. 拉内容详情，拿正文、标签、时长和数据；视频能转文字的也拉一下。
2. 拉作者最近作品，看这条比他平时高出多少。
3. 读热门评论，看观众被什么打动。
4. 拆解开头钩子、结构、选题和发布时间，区分可复用的部分和运气成分。

## 安装

- SKILL.md：[/.well-known/agent-skills/viral-post-breakdown/SKILL.md](https://feedmcp.com/.well-known/agent-skills/viral-post-breakdown/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「爆款拆解」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/viral-post-breakdown/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/viral-post-breakdown/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/viral-post-breakdown/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/viral-post-breakdown/](https://feedmcp.com/zh/skills/viral-post-breakdown/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
