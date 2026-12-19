---
title: "评论区分析 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「评论区分析」Agent Skill：用户给出任一平台的帖子或视频链接（或 ID），想收集、总结或分析评论时，让 Claude、Codex、Cursor 等 AI 按步骤调用 14 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/comment-analysis/"
---
# 评论区分析（Agent Skill）

FeedMCP 的「评论区分析」Agent Skill：用户给出任一平台的帖子或视频链接（或 ID），想收集、总结或分析评论时，让 Claude、Codex、Cursor 等 AI 按步骤调用 14 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 这条视频下面大家在夸什么、骂什么？
- 帮我把这条小红书笔记的评论导出来做情绪分析
- 用户在评论区最常问的问题是什么？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`douyin.videos.comments.list`](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音作品评论 | $0.003 |
| [`xiaohongshu.notes.comments.list`](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 小红书笔记评论 | $0.03 |
| [`bilibili.videos.comments.list`](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站视频评论 | $0.003 |
| [`weibo.posts.comments.list`](https://feedmcp.com/zh/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博评论 | $0.003 |
| [`kuaishou.videos.comments.list`](https://feedmcp.com/zh/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手作品评论 | $0.003 |
| [`wechat_channels.videos.comments.list`](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 视频号作品评论 | $0.03 |
| [`wechat_mp.articles.comments.list`](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号文章留言 | $0.03 |
| [`zhihu.answers.comments.list`](https://feedmcp.com/zh/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 知乎回答的评论 | $0.003 |
| [`tiktok.videos.comments.list`](https://feedmcp.com/zh/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 视频评论 | $0.003 |
| [`youtube.videos.comments.list`](https://feedmcp.com/zh/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | YouTube 视频评论 | $0.003 |
| [`instagram.posts.comments.list`](https://feedmcp.com/zh/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Instagram 帖子评论 | $0.006 |
| [`reddit.posts.comments.list`](https://feedmcp.com/zh/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Reddit 帖子的评论 | $0.006 |
| [`facebook.posts.comments.list`](https://feedmcp.com/zh/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Facebook 帖子的评论 | $0.006 |
| [`x.posts.replies.list`](https://feedmcp.com/zh/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 帖子的回复 | $0.003 |

## 做法

1. 从链接判断平台和帖子 ID，大多数接口直接接受分享链接和短链。
2. 调用对应平台的评论接口，用返回的 cursor 翻页，直到条数够用（一页一般约 20 条）。
3. 重要的楼层再用对应的 `*.comments.replies.list` 拉二级回复。
4. 按好评、槽点、提问、购买意向分组，按点赞加权，并引用有代表性的原话。

## 不写代码先试试

[免费在线工具 →](https://feedmcp.com/zh/tools/douyin-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 安装

- SKILL.md：[/.well-known/agent-skills/comment-analysis/SKILL.md](https://feedmcp.com/.well-known/agent-skills/comment-analysis/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「评论区分析」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/comment-analysis/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/comment-analysis/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/comment-analysis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/comment-analysis/](https://feedmcp.com/zh/skills/comment-analysis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
