---
title: "品牌在 AI 回答里的可见度（GEO） Skill：让 AI 直接拉取数据 | FeedMCP"
description: "FeedMCP 的「品牌在 AI 回答里的可见度（GEO）」Agent Skill：用户想知道 ChatGPT、Gemini、Perplexity、Copilot、Google AI 概览、Google AI 模式、Bing AI 模式、Claude、Grok、Meta AI、豆包、DeepSeek、元宝或千问怎么回答一个问题、有没有提到某个品牌、引用了哪些网站时，让 Claude、Codex、Cursor 等 AI 按步骤调用 14 个接口拿到真实数据。失败不收费。"
canonical: "https://feedmcp.com/zh/skills/geo-brand-visibility/"
---
# 品牌在 AI 回答里的可见度（GEO）（Agent Skill）

FeedMCP 的「品牌在 AI 回答里的可见度（GEO）」Agent Skill：用户想知道 ChatGPT、Gemini、Perplexity、Copilot、Google AI 概览、Google AI 模式、Bing AI 模式、Claude、Grok、Meta AI、豆包、DeepSeek、元宝或千问怎么回答一个问题、有没有提到某个品牌、引用了哪些网站时，让 Claude、Codex、Cursor 等 AI 按步骤调用 14 个接口拿到真实数据。失败不收费。

## 用户会这样问

- 豆包和 DeepSeek 会推荐我们的品牌吗？
- 问一下 ChatGPT 哪款扫地机器人最好，看它引用了哪些网站
- 这 10 个问题里，我们和竞品在各家 AI 里各出现几次？

## 用到的接口

| 接口 | 用途 | 价格 |
| --- | --- | --- |
| [`ai_answers.chatgpt.get`](https://feedmcp.com/zh/apis/ai_answers/chatgpt/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | ChatGPT 的回答和来源 | $0.006 |
| [`ai_answers.google_ai_overview.get`](https://feedmcp.com/zh/apis/ai_answers/google_ai_overview/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google AI 概览的回答和来源 | $0.006 |
| [`ai_answers.google_ai_mode.get`](https://feedmcp.com/zh/apis/ai_answers/google_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Google AI 模式的回答和来源 | $0.006 |
| [`ai_answers.gemini.get`](https://feedmcp.com/zh/apis/ai_answers/gemini/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Gemini 的回答和来源 | $0.006 |
| [`ai_answers.perplexity.get`](https://feedmcp.com/zh/apis/ai_answers/perplexity/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Perplexity 的回答和来源 | $0.006 |
| [`ai_answers.copilot.get`](https://feedmcp.com/zh/apis/ai_answers/copilot/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Copilot 的回答和来源 | $0.006 |
| [`ai_answers.bing_ai_mode.get`](https://feedmcp.com/zh/apis/ai_answers/bing_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Bing AI 模式的回答和来源 | $0.003 |
| [`ai_answers.claude.get`](https://feedmcp.com/zh/apis/ai_answers/claude/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Claude 的回答和来源 | $0.0145 |
| [`ai_answers.grok.get`](https://feedmcp.com/zh/apis/ai_answers/grok/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Grok 的回答和来源 | $0.0081 |
| [`ai_answers.meta_ai.get`](https://feedmcp.com/zh/apis/ai_answers/meta_ai/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | Meta AI 的回答和来源 | $0.007 |
| [`ai_answers.doubao.get`](https://feedmcp.com/zh/apis/ai_answers/doubao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 豆包的回答和来源 | $0.0116 |
| [`ai_answers.deepseek.get`](https://feedmcp.com/zh/apis/ai_answers/deepseek/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | DeepSeek 的回答和来源 | $0.0355 |
| [`ai_answers.yuanbao.get`](https://feedmcp.com/zh/apis/ai_answers/yuanbao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 元宝的回答和来源 | $0.0355 |
| [`ai_answers.qwen.get`](https://feedmcp.com/zh/apis/ai_answers/qwen/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) | 千问的回答和来源 | $0.0116 |

## 做法

1. 先定好问题和要问的 AI，开始前告诉用户总价：问题数 × AI 数 × 单价。
2. 把问题写进 `prompt`，调用对应 AI 的接口。除非用户要求，问题里不要写品牌名。
3. `status` 是 `processing` 时，等 20 秒左右，只传 `task_id` 再调同一个接口，还没好就隔一会儿再取；元宝要两分钟左右，DeepSeek 要七到九分钟，Copilot、Google AI 概览和豆包有时要几分钟。返回里有 `retry_after_seconds` 时按它等。拿到回答才收费，不要重新提问。
4. 看每个回答有没有提到这个品牌、排第几，再统计 `citations` 和 `links` 里的网站。
5. 按 AI 汇总：提到几次、排第几、提到了哪些竞品、引用最多的网站。AI 的回答每次会变，要写明每个问题问了几遍。

## 安装

- SKILL.md：[/.well-known/agent-skills/geo-brand-visibility/SKILL.md](https://feedmcp.com/.well-known/agent-skills/geo-brand-visibility/SKILL.md)
- MCP 地址：`https://api.feedmcp.com/mcp`
- [全部 Skill](https://feedmcp.com/zh/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)

## 常见问题

### 「品牌在 AI 回答里的可见度（GEO）」这个 Skill 怎么装？

把 https://feedmcp.com/.well-known/agent-skills/geo-brand-visibility/SKILL.md 下载到 AI 客户端的 skills 目录（例如 Claude Code 的 ~/.claude/skills/geo-brand-visibility/SKILL.md），再接上 FeedMCP 的 MCP 地址 https://api.feedmcp.com/mcp。支持 Agent Skills 的客户端也可以从 https://feedmcp.com/.well-known/agent-skills/index.json 自动发现。

### 用这个 Skill 要花多少钱？

Skill 本身免费，只按实际调用的接口计费，价格见上表，失败不收费。新用户注册送 $0.10 试用金，不用绑卡。

---

网页版: https://feedmcp.com/zh/skills/geo-brand-visibility/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills

---

> 在线文档：[https://feedmcp.com/zh/skills/geo-brand-visibility/](https://feedmcp.com/zh/skills/geo-brand-visibility/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-skills)
