---
title: "Google AI 概览的回答和来源 API：每次 $0.006 | FeedMCP"
description: "问 Google AI 概览一个问题，拿到完整回答，以及引用的来源；这个词没有出现 AI 概览时会直接告诉你，不收费。用来看你的品牌有没有被提到、AI 参考了哪些网站。 拿到回答一次 $0.006，同一个回答用 `task_id` 再取不重复收费。还在处理中、AI 没有回答、提问失败、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/ai_answers/google_ai_overview/get/"
---
[数据接口](../../../apis.md) / [AI 回答（GEO）](../../ai_answers.md)


# Google AI 概览的回答和来源 API

问 Google AI 概览一个问题，拿到完整回答，以及引用的来源；这个词没有出现 AI 概览时会直接告诉你，不收费。用来看你的品牌有没有被提到、AI 参考了哪些网站。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/ai_answers/google_ai_overview/get` |
| ID | `ai_answers.google_ai_overview.get` |
| 价格 | **$0.006** / 次 |
| 返回 | 一个 AI 回答对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 一般几秒到三四分钟答完。45 秒内没答完，会先返回 `status: "processing"` 和 `task_id`，这时不收费；过 20 秒只传 `task_id` 再调一次，还没好就隔一会儿再取。调用方的超时时间设 60 秒。来源有时是具体页面，有时只到网站；`title` 是那一页的标题。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `prompt` | string | <span class="nw">二选一</span> | 要问的问题，最多 2000 个字，什么语言都行。每次都是新对话 |
| `task_id` | string | <span class="nw">二选一</span> | 上次返回「处理中」时给的 task_id：用它取回答，不会重新提问。24 小时内有效，同一个回答只收一次钱 |
| `country` | `US` / `GB` / `CA` / `AU` / `NZ` / `IE` / `IN` / `SG` / `JP` / `KR` / `TW` / `MY` / `TH` / `ID` / `PH` / `VN` / `DE` / `FR` / `ES` / `IT` / `NL` / `SE` / `PL` / `CH` / `AT` / `BE` / `PT` / `DK` / `NO` / `FI` / `TR` / `AE` / `SA` / `IL` / `ZA` / `BR` / `MX` / `AR` / `CL` / `CO` | 否 | 从哪个国家提问，两位国家代码，默认 `US` |
| `language` | `en` / `zh-CN` / `zh-TW` / `ja` / `ko` / `es` / `fr` / `de` / `it` / `pt` / `pt-BR` / `nl` / `pl` / `ru` / `tr` / `ar` / `id` / `th` / `vi` / `hi` | 否 | Google 的界面语言，用中文提问时传 zh-CN，默认 `en` |
| `sample` | integer | 否 | 同一个问题想同时问几遍时，每遍填不同的数字。前一遍还没答完，又用同一个数字来问，会接着等那一遍，不会重复提问，默认 `1` |

## 返回字段

`data.item` 是一个「AI 回答」对象，所有 AI 字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `platform` | string | 固定是 ai_answers |
| `type` | string | 固定是 answer |
| `engine` | string | 哪家 AI，和接口名里的一样，例如 chatgpt、gemini |
| `status` | string | completed 已答完；processing 还在答，这次没扣费，过一会儿只传 task_id 再调一次 |
| `task_id` | string | 取这个回答用的编号，24 小时内有效。已经收过费的回答再取不收费 |
| `retry_after_seconds` | number | 建议隔多少秒再来取（只有 processing 时有） |
| `prompt` | string \| null | 问的问题 |
| `text` | string | 回答正文，纯文字 |
| `markdown` | string \| null | 回答正文，保留标题、列表和表格（Bing AI 模式、Grok、Meta AI、豆包和千问没有，是 null） |
| `country` | string \| null | 从哪个国家提问的（不能选国家的 AI，这里是 null） |
| `citations` | object[] | 回答的来源：position 第几条、url、title、site 网站。Google 的两个有时只给到网站，不到具体页面；豆包、千问和 Grok 给的是它参考的网页，不分有没有在正文里引用 |
| `links` | object[] | 回答里带的链接：url、text、site。豆包、千问和元宝的是回答里展示的视频 |
| `search_queries` | string[] | 它搜过的词（现在豆包、千问和 Grok 有，别家是空的） |
| `answered_at` | string \| null | 回答的时间，ISO 8601，UTC |

## 什么时候扣费

拿到回答一次 $0.006，同一个回答用 `task_id` 再取不重复收费。还在处理中、AI 没有回答、提问失败、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=ai_answers.google_ai_overview.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/ai_answers/google_ai_overview/get?prompt=What+is+the+best+robot+vacuum+for+a+small+apartment%3F" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/ai_answers/google_ai_overview/get",
    params={"prompt": "What is the best robot vacuum for a small apartment?"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/ai_answers/google_ai_overview/get?prompt=What+is+the+best+robot+vacuum+for+a+small+apartment%3F", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "ai_answers.google_ai_overview.get",
  "params": {
    "prompt": "What is the best robot vacuum for a small apartment?"
  },
  "max_price": "0.006"
}
```

## 返回示例

示例数据是虚构的，格式和真实返回一致。

```json
{
  "code": "ok",
  "request_id": "req_7Qm2kXb9TzLp",
  "data": {
    "item": {
      "platform": "ai_answers",
      "type": "answer",
      "engine": "google_ai_overview",
      "prompt": "What is the best robot vacuum for a small apartment?",
      "status": "completed",
      "task_id": "",
      "text": "For a small apartment, look for a slim body, reliable obstacle avoidance and a self-emptying dock.",
      "markdown": "**For a small apartment, look for a slim body, reliable obstacle avoidance and a self-emptying dock.**",
      "country": "US",
      "citations": [
        {
          "position": 1,
          "url": "https://example.com/review-1",
          "title": "Best robot vacuums for apartments 1",
          "site": "example.com"
        },
        {
          "position": 2,
          "url": "https://example.com/review-2",
          "title": "Best robot vacuums for apartments 2",
          "site": "example.com"
        },
        {
          "position": 3,
          "url": "https://example.com/review-3",
          "title": "Best robot vacuums for apartments 3",
          "site": "example.com"
        }
      ],
      "links": [
        {
          "url": "https://example.com/review-1",
          "text": "Example review",
          "site": "example.com"
        }
      ],
      "search_queries": [],
      "answered_at": "2025-11-18T10:00:00.000Z"
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "ai_answers.google_ai_overview.get",
    "platform": "ai_answers",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.006",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## AI 回答（GEO）的其他接口

- [ChatGPT 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/chatgpt/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Google AI 模式的回答和来源](https://feedmcp.com/zh/apis/ai_answers/google_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Gemini 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/gemini/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Perplexity 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/perplexity/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Copilot 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/copilot/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Bing AI 模式的回答和来源](https://feedmcp.com/zh/apis/ai_answers/bing_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [Claude 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/claude/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0145
- [Grok 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/grok/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0081
- [Meta AI 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/meta_ai/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.007
- [豆包的回答和来源](https://feedmcp.com/zh/apis/ai_answers/doubao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0116
- [DeepSeek 的回答和来源](https://feedmcp.com/zh/apis/ai_answers/deepseek/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0355
- [元宝的回答和来源](https://feedmcp.com/zh/apis/ai_answers/yuanbao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0355
- [千问的回答和来源](https://feedmcp.com/zh/apis/ai_answers/qwen/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0116

## 常见问题

### Google AI 概览的回答和来源接口多少钱？

拿到回答一次 $0.006，同一个回答用 `task_id` 再取不重复收费。还在处理中、AI 没有回答、提问失败、超时都不收费。

### 需要这个 AI 的账号吗？

不需要，把问题写进 `prompt` 就行。

### 同一个问题每次回答一样吗？

不一样，说法和引用都可能变。想看得准，同一个问题多问几遍再统计。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `ai_answers.google_ai_overview.get`。

---

网页版: https://feedmcp.com/zh/apis/ai_answers/google_ai_overview/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/ai_answers/google_ai_overview/get/](https://feedmcp.com/zh/apis/ai_answers/google_ai_overview/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
