---
title: "品牌全网提及 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「品牌全网提及」Agent Skill：用户想找出并总结多个平台上提到某个品牌、产品或关键词的内容时，让 Claude、Codex、Cursor 等 AI 按步骤调用 11 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/brand-mentions/"
---
# 品牌全网提及（Agent Skill）

FeedMCP 的「品牌全网提及」Agent Skill：用户想找出并总结多个平台上提到某个品牌、产品或关键词的内容时，让 Claude、Codex、Cursor 等 AI 按步骤调用 11 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 我们品牌最近在各平台被怎么说？
- 搜一下这个产品名在小红书、抖音、微博的讨论
- 有没有关于我们的负面内容在发酵？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`search.posts`](https://feedmcp.com/zh/social-listening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills#cross-platform-search) | 一个关键词同时搜多个平台，合并成一个列表 | 按实际搜到的平台合计（最多 16 个平台），只收成功的平台 |
| [`xiaohongshu.notes.search`](https://feedmcp.com/zh/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书笔记搜索 | $0.04 |
| [`douyin.videos.search`](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音视频搜索 | $0.03 |
| [`weibo.posts.search`](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博实时搜索 | $0.003 |
| [`wechat_mp.articles.search`](https://feedmcp.com/zh/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号文章搜索 | $0.03 |
| [`bilibili.videos.search`](https://feedmcp.com/zh/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站视频搜索 | $0.003 |
| [`zhihu.posts.search`](https://feedmcp.com/zh/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 知乎内容搜索 | $0.003 |
| [`x.posts.search`](https://feedmcp.com/zh/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 帖子搜索 | $0.01 |
| [`reddit.posts.search`](https://feedmcp.com/zh/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Reddit 帖子搜索 | $0.006 |
| [`tiktok.videos.search`](https://feedmcp.com/zh/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 视频搜索 | $0.003 |
| [`youtube.videos.search`](https://feedmcp.com/zh/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 视频搜索 | $0.003 |

## 做法

1. 先用 `search.posts` 一次搜多个平台，看品牌主要在哪里被讨论。
2. 在命中最多的平台，用该平台自己的搜索接口深挖。
3. 互动最高的几条再拉评论，看真实态度而不只是正文。
4. 按平台给出声量、主要话题、正负面例子，以及正在快速扩散的内容。

## 安装

- SKILL.md：[/.well-known/agent-skills/brand-mentions/SKILL.md](https://feedmcp.com/.well-known/agent-skills/brand-mentions/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「品牌全网提及」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/brand-mentions/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/brand-mentions/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/brand-mentions/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/brand-mentions/](https://feedmcp.com/zh/skills/brand-mentions/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
