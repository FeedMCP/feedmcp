---
title: "Doubao answer and sources API: $0.0116 a call | FeedMCP"
description: "Ask Doubao a question and get the full answer plus the pages it used and the searches it ran. See whether your brand is mentioned and which sites the AI relies on. This is the website, not signed in. $0.0116 per answer you receive; collecting the same answer again with `task_id` is free. Answers still being processed, questions the AI did not answer, failures and timeouts are free."
canonical: "https://feedmcp.com/apis/ai_answers/doubao/get/"
---
[Data APIs](../../../apis.md) / [AI answers (GEO)](../../ai_answers.md)


# Doubao answer and sources API

Ask Doubao a question and get the full answer plus the pages it used and the searches it ran. See whether your brand is mentioned and which sites the AI relies on. This is the website, not signed in.

| Item | Value |
| --- | --- |
| Endpoint | `GET https://api.feedmcp.com/v1/ai_answers/doubao/get` |
| ID | `ai_answers.doubao.get` |
| Price | **$0.0116** / call |
| Returns | One AI answer object |
| Auth | `Authorization: Bearer $FEEDMCP_API_KEY` |

> It usually takes 30 seconds to four minutes. If it is not done within 45 seconds you get `status: "processing"` and a `task_id`, free of charge; call again 20 seconds later with only `task_id`, and repeat until it is done. Set your client timeout to 60 seconds. This is what Doubao’s website answers without signing in, so it can differ from the app or a signed-in account. `citations` lists the pages it used, often Douyin videos; the text does not mark which sentence came from which.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `prompt` | string | <span class="nw">one of</span> | The question to ask, up to 2,000 characters, in any language. Every call is a new conversation |
| `task_id` | string | <span class="nw">one of</span> | The task_id from an answer that was still processing: collects that answer instead of asking again. Valid for 24 hours; one answer is only charged once |
| `sample` | integer | no | To ask the same question several times at once, give each call a different number. Asking again with the same number while the first is still running waits for that answer instead of asking twice; default `1` |

## Returned fields

`data.item` is one AI answer object, with the same fields for every AI:

| Field | Type | Description |
| --- | --- | --- |
| `platform` | string | Always ai_answers |
| `type` | string | Always answer |
| `engine` | string | Which AI, as in the endpoint name, such as chatgpt or gemini |
| `status` | string | completed, or processing: still answering and not charged yet; call again later with only task_id |
| `task_id` | string | Collects this answer, valid for 24 hours. Collecting an answer you already paid for is free |
| `retry_after_seconds` | number | Suggested seconds to wait before calling again (only while processing) |
| `prompt` | string \| null | The question asked |
| `text` | string | The answer as plain text |
| `markdown` | string \| null | The answer with headings, lists and tables (null for Bing AI Mode, Grok, Meta AI, Doubao and Qwen) |
| `country` | string \| null | Country it was asked from (null for AIs without a country option) |
| `citations` | object[] | Sources of the answer: position, url, title and site. The two Google ones sometimes give the site, not the exact page; Doubao, Qwen and Grok list the pages they used, whether or not the text cites them |
| `links` | object[] | Links in the answer: url, text and site. For Doubao, Qwen and Yuanbao these are the videos shown with it |
| `search_queries` | string[] | Searches it ran (Doubao, Qwen and Grok for now; empty for the others) |
| `answered_at` | string \| null | When it was answered, ISO 8601, UTC |

## When you are charged

$0.0116 per answer you receive; collecting the same answer again with `task_id` is free. Answers still being processed, questions the AI did not answer, failures and timeouts are free.

Each answer carries `meta.billing`: what this call cost and the balance left.

## Request

Want to see a real response first? Sign in and run it in the console [Playground](https://feedmcp.com/console/playground/?endpoint=ai_answers.doubao.get&utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): same price, failed calls are free.

### cURL

```bash
curl "https://api.feedmcp.com/v1/ai_answers/doubao/get?prompt=%E9%80%82%E5%90%88%E5%B0%8F%E6%88%B7%E5%9E%8B%E7%9A%84%E6%89%AB%E5%9C%B0%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8E%A8%E8%8D%90%E5%93%AA%E6%AC%BE%EF%BC%9F" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/ai_answers/doubao/get",
    params={"prompt": "适合小户型的扫地机器人推荐哪款？"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/ai_answers/doubao/get?prompt=%E9%80%82%E5%90%88%E5%B0%8F%E6%88%B7%E5%9E%8B%E7%9A%84%E6%89%AB%E5%9C%B0%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8E%A8%E8%8D%90%E5%93%AA%E6%AC%BE%EF%BC%9F", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

From an AI with FeedMCP installed, the `call` tool:

```json
{
  "endpoint": "ai_answers.doubao.get",
  "params": {
    "prompt": "适合小户型的扫地机器人推荐哪款？"
  },
  "max_price": "0.0116"
}
```

## Response

The data below is made up; the shape is the real one.

```json
{
  "code": "ok",
  "request_id": "req_7Qm2kXb9TzLp",
  "data": {
    "item": {
      "platform": "ai_answers",
      "type": "answer",
      "engine": "doubao",
      "prompt": "适合小户型的扫地机器人推荐哪款？",
      "status": "completed",
      "task_id": "",
      "text": "小户型优先看三点：机身够薄，能进床底；避障可靠，地上有电线也不怕；基站占地小。\n\n预算有限先选水箱版，能接水路再考虑上下水版。",
      "markdown": null,
      "country": null,
      "citations": [
        {
          "position": 1,
          "url": "https://example.com/guide-1",
          "title": "小户型扫地机器人选购指南 1",
          "site": "example.com"
        },
        {
          "position": 2,
          "url": "https://example.com/guide-2",
          "title": "小户型扫地机器人选购指南 2",
          "site": "example.com"
        },
        {
          "position": 3,
          "url": "https://example.com/guide-3",
          "title": "小户型扫地机器人选购指南 3",
          "site": "example.com"
        }
      ],
      "links": [
        {
          "url": "https://example.com/video-1",
          "text": "小户型扫地机器人实测",
          "site": "example.com"
        }
      ],
      "search_queries": [
        "小户型扫地机器人推荐",
        "扫地机器人选购要点"
      ],
      "answered_at": "2025-11-18T10:00:00.000Z"
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "ai_answers.doubao.get",
    "platform": "ai_answers",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0116",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

Errors are described in [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis): each says whether you were charged (`charged`) and whether to retry (`retry`).

## Other AI answers (GEO) endpoints

- [ChatGPT answer and sources](https://feedmcp.com/apis/ai_answers/chatgpt/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Google AI Overview answer and sources](https://feedmcp.com/apis/ai_answers/google_ai_overview/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Google AI Mode answer and sources](https://feedmcp.com/apis/ai_answers/google_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Gemini answer and sources](https://feedmcp.com/apis/ai_answers/gemini/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Perplexity answer and sources](https://feedmcp.com/apis/ai_answers/perplexity/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Copilot answer and sources](https://feedmcp.com/apis/ai_answers/copilot/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.006
- [Bing AI Mode answer and sources](https://feedmcp.com/apis/ai_answers/bing_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.003
- [Claude answer and sources](https://feedmcp.com/apis/ai_answers/claude/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0145
- [Grok answer and sources](https://feedmcp.com/apis/ai_answers/grok/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0081
- [Meta AI answer and sources](https://feedmcp.com/apis/ai_answers/meta_ai/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.007
- [DeepSeek answer and sources](https://feedmcp.com/apis/ai_answers/deepseek/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0355
- [Yuanbao answer and sources](https://feedmcp.com/apis/ai_answers/yuanbao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0355
- [Qwen answer and sources](https://feedmcp.com/apis/ai_answers/qwen/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)：$0.0116

## Questions

### How much does the Doubao answer and sources endpoint cost?

$0.0116 per answer you receive; collecting the same answer again with `task_id` is free. Answers still being processed, questions the AI did not answer, failures and timeouts are free.

### Do I need an account with this AI?

No. Just put the question in `prompt`.

### Is the answer the same every time?

No. The wording and the sources can change, so ask several times and count.

### How do I use it from an AI?

Install the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) and ask; your AI calls `ai_answers.doubao.get`.

---

HTML version: https://feedmcp.com/apis/ai_answers/doubao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/ai_answers/doubao/get/](https://feedmcp.com/apis/ai_answers/doubao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
