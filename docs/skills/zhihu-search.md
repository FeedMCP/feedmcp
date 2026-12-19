---
title: "Zhihu search and answers Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Zhihu search and answers Agent Skill: use it when the user wants Zhihu questions, answers or discussions on a topic. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/zhihu-search/"
---
# Zhihu search and answers (Agent Skill)

FeedMCP's Zhihu search and answers Agent Skill: use it when the user wants Zhihu questions, answers or discussions on a topic. Claude, Codex, Cursor and other agents call 7 endpoints step by step. Failed calls are free.

## Typical requests

- What do the top Zhihu answers say about this question?
- Search Zhihu discussions about this brand
- Summarize the answers under this Zhihu question

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`zhihu.posts.search`](https://feedmcp.com/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu search | $0.003 |
| [`zhihu.questions.get`](https://feedmcp.com/apis/zhihu/questions/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu question | $0.003 |
| [`zhihu.questions.answers.list`](https://feedmcp.com/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu question answers | $0.003 |
| [`zhihu.answers.get`](https://feedmcp.com/apis/zhihu/answers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu answer | $0.003 |
| [`zhihu.answers.comments.list`](https://feedmcp.com/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu answer comments | $0.003 |
| [`zhihu.trends.list`](https://feedmcp.com/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu hot list | $0.003 |
| [`zhihu.users.get`](https://feedmcp.com/apis/zhihu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu profile | $0.003 |

## Steps

1. Search by keyword, or start from a question link.
2. List the question's answers and open the most upvoted ones in full.
3. Summarize the main positions with representative quotes.

## Install

- SKILL.md: [/.well-known/agent-skills/zhihu-search/SKILL.md](https://feedmcp.com/.well-known/agent-skills/zhihu-search/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Zhihu search and answers skill?

Save https://feedmcp.com/.well-known/agent-skills/zhihu-search/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/zhihu-search/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/zhihu-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/zhihu-search/](https://feedmcp.com/skills/zhihu-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
