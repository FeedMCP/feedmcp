---
title: "热榜与趋势 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「热榜与趋势」Agent Skill：用户问现在什么在热、想找可以蹭的热点或选题时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/trending-topics/"
---
# 热榜与趋势（Agent Skill）

FeedMCP 的「热榜与趋势」Agent Skill：用户问现在什么在热、想找可以蹭的热点或选题时，让 Claude、Codex、Cursor 等 AI 按步骤调用 8 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 现在抖音、微博、B站都在热什么？
- 今天有什么热点可以蹭？
- 这个话题上过热搜吗？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`douyin.trends.list`](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 抖音热榜 | $0.003 |
| [`weibo.trends.list`](https://feedmcp.com/zh/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 微博热搜榜 | $0.003 |
| [`bilibili.trends.list`](https://feedmcp.com/zh/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | B 站热搜 | $0.003 |
| [`zhihu.trends.list`](https://feedmcp.com/zh/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 知乎热榜 | $0.003 |
| [`kuaishou.trends.list`](https://feedmcp.com/zh/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 快手热榜 | $0.003 |
| [`douyin.index.trends.list`](https://feedmcp.com/zh/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 巨量算数实时热点 | $0.003 |
| [`tiktok.trends.list`](https://feedmcp.com/zh/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | TikTok 热门搜索 | $0.003 |
| [`x.trends.list`](https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | X 热门趋势 | $0.01 |

## 做法

1. 调用用户关心的每个平台的热榜接口，单价低，返回实时榜单。
2. 把同时上了多个榜的话题合并，跨平台话题通常持续更久。
3. 有潜力的话题再搜一下，看品牌和博主已经怎么在用。
4. 给出排好序的短清单，并说明每个话题为什么适合用户的品牌或受众。

## 不写代码先试试

[免费在线工具 →](https://feedmcp.com/zh/tools/hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 安装

- SKILL.md：[/.well-known/agent-skills/trending-topics/SKILL.md](https://feedmcp.com/.well-known/agent-skills/trending-topics/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「热榜与趋势」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/trending-topics/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/trending-topics/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/trending-topics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/trending-topics/](https://feedmcp.com/zh/skills/trending-topics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
