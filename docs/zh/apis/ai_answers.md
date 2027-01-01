---
title: "AI 回答 API（GEO）：豆包、DeepSeek、ChatGPT、Gemini 的回答和引用来源，每次 $0.003 起 | FeedMCP"
description: "一个接口问 14 个 AI：ChatGPT、豆包、DeepSeek、元宝、千问、Google AI 概览、Gemini、Perplexity、Copilot、Claude、Grok 等，拿到完整回答和引用的来源。每次 $0.003 起，没答上来不收费，不需要这些 AI 的账号。"
canonical: "https://feedmcp.com/zh/apis/ai_answers/"
---
[数据接口](../apis.md) / AI 回答（GEO）


# AI 回答 API（GEO）

把一个问题发给 ChatGPT、豆包、DeepSeek、元宝、千问、Google AI 概览、Google AI 模式、Gemini、Perplexity、Copilot、Claude、Grok、Meta AI 或 Bing AI 模式，拿到完整回答和引用的来源。做 GEO 时用来看：AI 有没有提到你的品牌、排第几、参考了哪些网站。每次 **$0.003–$0.0355**，按次付费，**没答上来不收费**。

## 14 个接口

| AI | ID | 除了回答还给什么 | 一般多久答完 | 每次 |
| --- | --- | --- | --- | --- |
| [ChatGPT](https://feedmcp.com/zh/apis/ai_answers/chatgpt/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | `ai_answers.chatgpt.get` | 引用的网页和回答里的链接 | 半分钟左右 | $0.006 |
| [Google AI 概览](https://feedmcp.com/zh/apis/ai_answers/google_ai_overview/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | `ai_answers.google_ai_overview.get` | 引用的来源；这个词没有出现 AI 概览时会直接告诉你，不收费 | 几秒到三四分钟 | $0.006 |
| [Google AI 模式](https://feedmcp.com/zh/apis/ai_answers/google_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | `ai_answers.google_ai_mode.get` | 引用的网页 | 十秒左右 | $0.006 |
| [Gemini](https://feedmcp.com/zh/apis/ai_answers/gemini/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | `ai_answers.gemini.get` | 引用的网页 | 十到三十秒 | $0.006 |
| [Perplexity](https://feedmcp.com/zh/apis/ai_answers/perplexity/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | `ai_answers.perplexity.get` | 引用的网页 | 十几秒 | $0.006 |
| [Copilot](https://feedmcp.com/zh/apis/ai_answers/copilot/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | `ai_answers.copilot.get` | 引用的网页 | 一两分钟 | $0.006 |
| [Bing AI 模式](https://feedmcp.com/zh/apis/ai_answers/bing_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | `ai_answers.bing_ai_mode.get` | 引用的网页 | 二三十秒 | $0.003 |
| [Claude](https://feedmcp.com/zh/apis/ai_answers/claude/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | `ai_answers.claude.get` | 它上网搜索时引用的网页 | 四十多秒 | $0.0145 |
| [Grok](https://feedmcp.com/zh/apis/ai_answers/grok/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | `ai_answers.grok.get` | 参考的网页和它搜过的词 | 一分钟到一分半钟 | $0.0081 |
| [Meta AI](https://feedmcp.com/zh/apis/ai_answers/meta_ai/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | `ai_answers.meta_ai.get` | 引用的网页 | 半分钟左右 | $0.007 |
| [豆包](https://feedmcp.com/zh/apis/ai_answers/doubao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | `ai_answers.doubao.get` | 参考的网页和它搜过的词 | 半分钟到三四分钟 | $0.0116 |
| [DeepSeek](https://feedmcp.com/zh/apis/ai_answers/deepseek/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | `ai_answers.deepseek.get` | 引用的网页 | 七到九分钟 | $0.0355 |
| [元宝](https://feedmcp.com/zh/apis/ai_answers/yuanbao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | `ai_answers.yuanbao.get` | 引用的网页和回答里展示的视频 | 两分钟左右 | $0.0355 |
| [千问](https://feedmcp.com/zh/apis/ai_answers/qwen/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) | `ai_answers.qwen.get` | 参考的网页和它搜过的词 | 半分钟左右 | $0.0116 |

## 怎么用

1. 把问题写进 `prompt` 调一次，超时时间设 60 秒。
2. 45 秒内没答完，会先返回 `status: "processing"` 和 `task_id`，不收费。过 20 秒只传 `task_id` 再调一次，还没好就隔一会儿再取。多数半分钟左右就能答完，元宝要两分钟左右，DeepSeek 要七到九分钟，Copilot、Google AI 概览和豆包有时要几分钟。
3. 拿到回答才扣费，同一个回答只扣一次。

提问：

```bash
curl -G "https://api.feedmcp.com/v1/ai_answers/chatgpt/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "prompt=What is the best robot vacuum for a small apartment?"
```

没答完时，用返回的 `task_id` 再取：

```bash
curl -G "https://api.feedmcp.com/v1/ai_answers/chatgpt/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "task_id=$TASK_ID"
```

## 大概花多少钱

20 个问题各问 14 个 AI 一遍，是 280 次调用，$3.256。

## 在 AI 里用

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后，可以这样说：

- 「用 FeedMCP 问豆包、DeepSeek 和 ChatGPT：适合小户型的扫地机器人推荐哪款？列出每家推荐的品牌和参考的网站」
- 「把这 10 个问题各问一遍 ChatGPT 和豆包，数一数我的品牌出现了几次、排第几」
- 「看看 Perplexity 回答这个问题时参考了哪些网站，哪些还没提到过我们」

## 常见问题

### 需要这些 AI 的账号吗？

不需要。把问题写进 `prompt` 就行，不用你的账号，也不用它们的 API Key。

### 没等到回答会扣钱吗？

拿到回答一次 $0.006，同一个回答用 `task_id` 再取不重复收费。还在处理中、AI 没有回答、提问失败、超时都不收费。

### 同一个问题每次回答一样吗？

不一样，AI 每次的说法和引用都可能变。想看得准，同一个问题多问几遍再统计；要同时问几遍，就给 `sample` 传不同的数字。

### 能指定从哪个国家提问吗？

ChatGPT、Gemini、Google 的两个和 Bing AI 模式可以，用 `country` 传两位国家代码，默认 US。别的不能选。

### 可以用中文提问吗？

可以，什么语言都行，AI 一般用提问的语言回答。用中文问 Google AI 概览或 Bing AI 模式时，把 `language` 设成 zh-CN。

### 它会记得上一个问题吗？

不会，每次都是新对话。

### 来源能精确到哪一页吗？

能，给的是具体网页的链接。只有 Google AI 概览和 Google AI 模式有时只给到网站，`title` 是那一页的标题。AI 没有联网就回答时，`citations` 是空的，Claude 常常这样。

### 豆包、DeepSeek 这些问的是哪个版本？

豆包、千问、DeepSeek、元宝、Claude、Grok 和 Meta AI 都是网页版，豆包是不登录时的回答。App 和登录后的回答可能不一样，DeepSeek 官方 API 的也不一样。豆包、千问和 Grok 还给出它搜过的词（`search_queries`）。

---

网页版: https://feedmcp.com/zh/apis/ai_answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/ai_answers/](https://feedmcp.com/zh/apis/ai_answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
