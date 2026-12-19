---
title: "公众号文章导出 Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「公众号文章导出」Agent Skill：用户给出公众号文章链接或账号，想要正文、阅读数据或历史文章时，让 Claude、Codex、Cursor 等 AI 按步骤调用 5 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/wechat-article-export/"
---
# 公众号文章导出（Agent Skill）

FeedMCP 的「公众号文章导出」Agent Skill：用户给出公众号文章链接或账号，想要正文、阅读数据或历史文章时，让 Claude、Codex、Cursor 等 AI 按步骤调用 5 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 把这篇公众号文章转成 Markdown
- 这篇文章的阅读数和在看数是多少？
- 导出这个公众号的历史文章列表

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`wechat_mp.articles.get`](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号文章全文 | $0.03 |
| [`wechat_mp.articles.stats`](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号文章阅读数和互动 | $0.03 |
| [`wechat_mp.articles.comments.list`](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号文章留言 | $0.03 |
| [`wechat_mp.accounts.get`](https://feedmcp.com/zh/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号资料 | $0.03 |
| [`wechat_mp.accounts.articles.list`](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 公众号历史文章 | $0.03 |

## 做法

1. 单篇文章：拉正文（Markdown）和阅读数据。
2. 整个账号：翻页拉文章列表，再挑重要的拉数据。
3. 需要看读者反应的文章再拉留言。

## 不写代码先试试

[免费在线工具 →](https://feedmcp.com/zh/tools/wechat-article-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 安装

- SKILL.md：[/.well-known/agent-skills/wechat-article-export/SKILL.md](https://feedmcp.com/.well-known/agent-skills/wechat-article-export/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「公众号文章导出」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/wechat-article-export/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/wechat-article-export/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/wechat-article-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/wechat-article-export/](https://feedmcp.com/zh/skills/wechat-article-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
