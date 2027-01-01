---
title: "Brand visibility in AI answers (GEO) Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Brand visibility in AI answers (GEO) Agent Skill: use it when the user wants to know what ChatGPT, Gemini, Perplexity, Copilot, Google AI Overview, Google AI Mode, Bing AI Mode, Claude, Grok, Meta AI, Doubao, DeepSeek, Yuanbao or Qwen answer to a question, whether a brand is mentioned, or which sites the AI cites. Claude, Codex, Cursor and other agents call 14 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/geo-brand-visibility/"
---
# Brand visibility in AI answers (GEO) (Agent Skill)

FeedMCP's Brand visibility in AI answers (GEO) Agent Skill: use it when the user wants to know what ChatGPT, Gemini, Perplexity, Copilot, Google AI Overview, Google AI Mode, Bing AI Mode, Claude, Grok, Meta AI, Doubao, DeepSeek, Yuanbao or Qwen answer to a question, whether a brand is mentioned, or which sites the AI cites. Claude, Codex, Cursor and other agents call 14 endpoints step by step. Failed calls are free.

## Typical requests

- Does ChatGPT recommend our brand?
- Ask Perplexity for the best robot vacuum and list the sites it cites
- Across these 10 questions, how often do we and our competitors show up in AI answers?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`ai_answers.chatgpt.get`](https://feedmcp.com/apis/ai_answers/chatgpt/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | ChatGPT answer and sources | $0.006 |
| [`ai_answers.google_ai_overview.get`](https://feedmcp.com/apis/ai_answers/google_ai_overview/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Google AI Overview answer and sources | $0.006 |
| [`ai_answers.google_ai_mode.get`](https://feedmcp.com/apis/ai_answers/google_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Google AI Mode answer and sources | $0.006 |
| [`ai_answers.gemini.get`](https://feedmcp.com/apis/ai_answers/gemini/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Gemini answer and sources | $0.006 |
| [`ai_answers.perplexity.get`](https://feedmcp.com/apis/ai_answers/perplexity/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Perplexity answer and sources | $0.006 |
| [`ai_answers.copilot.get`](https://feedmcp.com/apis/ai_answers/copilot/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Copilot answer and sources | $0.006 |
| [`ai_answers.bing_ai_mode.get`](https://feedmcp.com/apis/ai_answers/bing_ai_mode/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bing AI Mode answer and sources | $0.003 |
| [`ai_answers.claude.get`](https://feedmcp.com/apis/ai_answers/claude/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Claude answer and sources | $0.0145 |
| [`ai_answers.grok.get`](https://feedmcp.com/apis/ai_answers/grok/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Grok answer and sources | $0.0081 |
| [`ai_answers.meta_ai.get`](https://feedmcp.com/apis/ai_answers/meta_ai/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Meta AI answer and sources | $0.007 |
| [`ai_answers.doubao.get`](https://feedmcp.com/apis/ai_answers/doubao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Doubao answer and sources | $0.0116 |
| [`ai_answers.deepseek.get`](https://feedmcp.com/apis/ai_answers/deepseek/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | DeepSeek answer and sources | $0.0355 |
| [`ai_answers.yuanbao.get`](https://feedmcp.com/apis/ai_answers/yuanbao/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Yuanbao answer and sources | $0.0355 |
| [`ai_answers.qwen.get`](https://feedmcp.com/apis/ai_answers/qwen/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Qwen answer and sources | $0.0116 |

## Steps

1. Settle on the questions and the AIs. Tell the user the total before you start: questions × AIs × price per call.
2. Call each AI's endpoint with the question in `prompt`. Do not put the brand name in the question unless the user asks for it.
3. If `status` is `processing`, wait about 20 seconds and call the same endpoint with only `task_id`, and repeat until it is done; Yuanbao takes about two minutes, DeepSeek seven to nine, and Copilot, Google AI Overview and Doubao can take a few. Wait for `retry_after_seconds` when it is given. It is free until the answer arrives; never ask the question again instead.
4. In each answer, check whether the brand appears and at what position, and count the sites in `citations` and `links`.
5. Report by AI: mentions, position, competitors named and most cited sites. Answers vary, so say how many times each question was asked.

## Install

- SKILL.md: [/.well-known/agent-skills/geo-brand-visibility/SKILL.md](https://feedmcp.com/.well-known/agent-skills/geo-brand-visibility/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Brand visibility in AI answers (GEO) skill?

Save https://feedmcp.com/.well-known/agent-skills/geo-brand-visibility/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/geo-brand-visibility/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/geo-brand-visibility/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/geo-brand-visibility/](https://feedmcp.com/skills/geo-brand-visibility/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
