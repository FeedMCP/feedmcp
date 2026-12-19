---
title: "Keyword heat Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Keyword heat Agent Skill: use it when the user wants search interest over time for a keyword in China (Douyin, WeChat, Xiaohongshu). Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/keyword-heat/"
---
# Keyword heat (Agent Skill)

FeedMCP's Keyword heat Agent Skill: use it when the user wants search interest over time for a keyword in China (Douyin, WeChat, Xiaohongshu). Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free.

## Typical requests

- How has this keyword trended on Douyin and WeChat?
- Which of these two brand terms is hotter?
- What related search terms go with this keyword?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.index.keywords.history`](https://feedmcp.com/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin keyword index | $0.01 |
| [`douyin.index.keywords.related`](https://feedmcp.com/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin related keywords | $0.003 |
| [`douyin.index.keywords.audience.get`](https://feedmcp.com/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin keyword audience | $0.003 |
| [`wechat.index.history`](https://feedmcp.com/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Index | $0.22 |
| [`wechat.keywords.related`](https://feedmcp.com/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Search suggestions | $0.22 |
| [`xiaohongshu.pgy.keywords.metrics`](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY keyword overview | $0.06 |
| [`xiaohongshu.pgy.keywords.history`](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY keyword daily index | $0.06 |
| [`xiaohongshu.pgy.keywords.related`](https://feedmcp.com/apis/xiaohongshu/pgy/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | PGY related keywords | $0.06 |

## Steps

1. Fetch the keyword's history on each platform the user cares about.
2. Compare peaks and trend direction; for two keywords, put them on the same timeline.
3. Add related keywords to suggest topics or search terms to target.

## Try it without code

[Free online tool →](https://feedmcp.com/tools/wechat-index/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## Install

- SKILL.md: [/.well-known/agent-skills/keyword-heat/SKILL.md](https://feedmcp.com/.well-known/agent-skills/keyword-heat/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Keyword heat skill?

Save https://feedmcp.com/.well-known/agent-skills/keyword-heat/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/keyword-heat/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/keyword-heat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/keyword-heat/](https://feedmcp.com/skills/keyword-heat/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
