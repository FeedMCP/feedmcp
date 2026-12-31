---
title: "AI Answer API for GEO: ChatGPT, Gemini, Perplexity & Google AI Overview Answers with Citations ($0.006) | FeedMCP"
description: "Ask 6 AIs one question and get the full answers with cited sources: ChatGPT, Google AI Overview, Google AI Mode, Gemini, Perplexity and Copilot. $0.006 a call, no answer no charge; $0.10 trial."
canonical: "https://feedmcp.com/apis/ai_answers/"
---
[Data APIs](../apis.md) / AI answers (GEO)


# AI Answer API for GEO

Send one question to ChatGPT, Google AI Overview, Google AI Mode, Gemini, Perplexity or Copilot and get the full answer with the sources it cites. Use it for generative engine optimization: does the AI mention your brand, where does it rank, and which sites does it rely on? **$0.006 a call**, pay per call, **no answer, no charge**.

## The 6 endpoints

| AI | ID | What you get besides the answer | Usual time | Per call |
| --- | --- | --- | --- | --- |
| [ChatGPT](https://feedmcp.com/apis/ai_answers/chatgpt/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | `ai_answers.chatgpt.get` | the pages it cites and the links in the answer | five to six minutes | $0.006 |
| [Google AI Overview](https://feedmcp.com/apis/ai_answers/google_ai_overview/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | `ai_answers.google_ai_overview.get` | the sites it cites; if the search shows no AI Overview you are told so and not charged | one to two minutes | $0.006 |
| [Google AI Mode](https://feedmcp.com/apis/ai_answers/google_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | `ai_answers.google_ai_mode.get` | the sites it cites and the links in the answer | about a minute | $0.006 |
| [Gemini](https://feedmcp.com/apis/ai_answers/gemini/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | `ai_answers.gemini.get` | the pages it cites | one to two minutes | $0.006 |
| [Perplexity](https://feedmcp.com/apis/ai_answers/perplexity/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | `ai_answers.perplexity.get` | the pages it cites | 10 to 20 seconds | $0.006 |
| [Copilot](https://feedmcp.com/apis/ai_answers/copilot/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | `ai_answers.copilot.get` | the pages it cites | one to two minutes | $0.006 |

## How it works

1. Call the endpoint with your question in `prompt`, with a client timeout of 60 seconds.
2. If it is not done within 45 seconds you get `status: "processing"` and a `task_id`, free of charge. Call again 20 seconds later with only `task_id`, and repeat until it is done. ChatGPT takes five to six minutes; most others finish within two.
3. You pay when you receive the answer, once per answer.

Ask:

```bash
curl -G "https://api.feedmcp.com/v1/ai_answers/chatgpt/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "prompt=What is the best robot vacuum for a small apartment?"
```

Not finished yet? Collect it with the `task_id` you got:

```bash
curl -G "https://api.feedmcp.com/v1/ai_answers/chatgpt/get" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY" \
  --data-urlencode "task_id=$TASK_ID"
```

## What it costs

Asking 20 questions on all 6 AIs is 120 calls, $0.72.

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed, you can say:

- "Ask ChatGPT, Gemini and Perplexity which robot vacuum is best for a small apartment, and list the brands and the sites each one cites."
- "Ask these 10 questions on ChatGPT and Google AI Overview and count how often my brand shows up and at what position."
- "Which sites does Perplexity rely on for this question, and which of them have never mentioned us?"

## Questions

### Do I need accounts with these AIs?

No. Put the question in `prompt`; you need neither an account nor an API key from them.

### Am I charged if the answer is not ready?

$0.006 per answer you receive; collecting the same answer again with `task_id` is free. Answers still being processed, questions the AI did not answer, failures and timeouts are free.

### Is the answer the same every time?

No. The wording and the sources can change each time. For a reliable picture, ask several times and count; to ask in parallel, give each call a different `sample` number.

### Can I choose the country?

Yes for ChatGPT, Gemini and the two Google ones: pass a two-letter code in `country` (default US). Perplexity and Copilot have no country option.

### Which languages can I ask in?

Any language; the AI usually answers in the language of the question. For Google AI Overview, set `language` to match your question.

### Does it remember my previous question?

No. Every call is a new conversation.

### Do the sources point to the exact page?

ChatGPT, Gemini, Perplexity and Copilot give links to the exact pages. Google AI Overview and Google AI Mode give the site, with the title of the page. When the AI answers without searching the web, `citations` is empty.

---

HTML version: https://feedmcp.com/apis/ai_answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/ai_answers/](https://feedmcp.com/apis/ai_answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
