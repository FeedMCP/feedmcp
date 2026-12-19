---
title: "Zhihu data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Zhihu data Agent Skill: use it when the user needs public Zhihu data. Claude, Codex, Cursor and other agents call 10 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-zhihu/"
---
# Zhihu data (Agent Skill)

FeedMCP's Zhihu data Agent Skill: use it when the user needs public Zhihu data. Claude, Codex, Cursor and other agents call 10 endpoints step by step. Failed calls are free.

## Typical requests

- Top Zhihu answers to this question
- Search Zhihu for discussion of this brand
- What is on Zhihu's trending list?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`zhihu.posts.search`](https://feedmcp.com/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu search | $0.003 |
| [`zhihu.trends.list`](https://feedmcp.com/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu hot list | $0.003 |
| [`zhihu.questions.get`](https://feedmcp.com/apis/zhihu/questions/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu question | $0.003 |
| [`zhihu.questions.answers.list`](https://feedmcp.com/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu question answers | $0.003 |
| [`zhihu.answers.get`](https://feedmcp.com/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu answer | $0.003 |
| [`zhihu.answers.comments.list`](https://feedmcp.com/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu answer comments | $0.003 |
| [`zhihu.users.get`](https://feedmcp.com/apis/zhihu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu profile | $0.003 |
| [`zhihu.users.answers.list`](https://feedmcp.com/apis/zhihu/users/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu user answers | $0.003 |
| [`zhihu.comments.replies.list`](https://feedmcp.com/apis/zhihu/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu comment replies | $0.003 |
| [`zhihu.users.search`](https://feedmcp.com/apis/zhihu/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu account search | $0.003 |

## Steps

1. Identify what the user gave you. A question ID is the number after /question/, an answer ID the number after /answer/; a user is the token after /people/
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-zhihu/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-zhihu/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Zhihu data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-zhihu/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-zhihu/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-zhihu/](https://feedmcp.com/skills/feedmcp-zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
