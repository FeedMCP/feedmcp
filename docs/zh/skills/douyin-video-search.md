---
title: "抖音视频搜索 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「抖音视频搜索」Agent Skill：用户想按关键词搜抖音视频时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/douyin-video-search/"
---
# 抖音视频搜索（Agent Skill）

FeedMCP 的「抖音视频搜索」Agent Skill：用户想按关键词搜抖音视频时，让 Claude、Codex、Cursor 等 AI 按步骤调用 3 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 在抖音搜一下「空气炸锅」的热门视频
- 抖音上关于这个话题的视频有哪些？
- 找最近一周点赞最多的相关视频

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`douyin.videos.search`](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音视频搜索 | $0.03 |
| [`douyin.index.videos.search`](https://feedmcp.com/zh/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数高指数视频 | $0.003 |
| [`douyin.videos.get`](https://feedmcp.com/zh/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音作品详情 | $0.003 |

## 做法

1. 用关键词搜索，用户给了排序和时间就带上。
2. 需要的话打开前几条看完整数据。
3. 总结头部视频的共同点。

## 安装

- SKILL.md：[/.well-known/agent-skills/douyin-video-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/douyin-video-search/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「抖音视频搜索」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/douyin-video-search/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/douyin-video-search/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/douyin-video-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/douyin-video-search/](https://feedmcp.com/zh/skills/douyin-video-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
