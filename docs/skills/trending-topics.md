---
title: "Trending topics Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Trending topics Agent Skill: use it when the user asks what is trending now, or wants trend ideas for content on one or more platforms. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/trending-topics/"
---
# Trending topics (Agent Skill)

FeedMCP's Trending topics Agent Skill: use it when the user asks what is trending now, or wants trend ideas for content on one or more platforms. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free.

## Typical requests

- What is trending on Douyin, Weibo and Bilibili right now?
- Which trends today could we jump on?
- Has this topic been on any trending list?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.trends.list`](https://feedmcp.com/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin trending list | $0.003 |
| [`weibo.trends.list`](https://feedmcp.com/apis/weibo/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo trending searches | $0.003 |
| [`bilibili.trends.list`](https://feedmcp.com/apis/bilibili/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili trending searches | $0.003 |
| [`zhihu.trends.list`](https://feedmcp.com/apis/zhihu/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu hot list | $0.003 |
| [`kuaishou.trends.list`](https://feedmcp.com/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou trending | $0.003 |
| [`douyin.index.trends.list`](https://feedmcp.com/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin live topics | $0.003 |
| [`tiktok.trends.list`](https://feedmcp.com/apis/tiktok/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok trending searches | $0.003 |
| [`x.trends.list`](https://feedmcp.com/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X trends | $0.01 |

## Steps

1. Call the trending endpoint of each platform the user cares about; they are cheap and return the live list.
2. Merge topics that appear on several lists, since cross-platform topics usually last longer.
3. For promising topics, run a quick platform search to see how brands or creators are already using them.
4. Return a short ranked list with the reason each topic fits the user's brand or audience.

## Try it without code

[Free online tool →](https://feedmcp.com/tools/hot-search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## Install

- SKILL.md: [/.well-known/agent-skills/trending-topics/SKILL.md](https://feedmcp.com/.well-known/agent-skills/trending-topics/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Trending topics skill?

Save https://feedmcp.com/.well-known/agent-skills/trending-topics/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/trending-topics/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/trending-topics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/trending-topics/](https://feedmcp.com/skills/trending-topics/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
