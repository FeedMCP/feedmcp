---
title: "YouTube data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's YouTube data Agent Skill: use it when the user needs public YouTube data. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/feedmcp-youtube/"
---
# YouTube data (Agent Skill)

FeedMCP's YouTube data Agent Skill: use it when the user needs public YouTube data. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free.

## Typical requests

- How is this YouTube channel doing?
- Search YouTube for related videos
- Get this video's comments and transcript

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`youtube.videos.search`](https://feedmcp.com/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube video search | $0.003 |
| [`youtube.videos.get`](https://feedmcp.com/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube video | $0.003 |
| [`youtube.videos.comments.list`](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube video comments | $0.003 |
| [`youtube.channels.get`](https://feedmcp.com/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube channel | $0.003 |
| [`youtube.channels.videos.list`](https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube channel videos | $0.003 |
| [`youtube.videos.comments.replies.list`](https://feedmcp.com/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube comment replies | $0.003 |
| [`youtube.channels.search`](https://feedmcp.com/apis/youtube/channels/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube channel search | $0.003 |
| [`youtube.videos.transcript.get`](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube transcript | $0.006 |

## Steps

1. Identify what the user gave you. A video ID is the 11 characters after v= in a link; a channel is the channel ID starting with UC (author.id in video and search results); @handles are not supported yet
2. Pick the endpoint from the table that matches the question; over MCP, `describe` shows its parameters for free.
3. For lists, page with the returned cursor only as far as the user needs.
4. Answer with the numbers and links from the results, and say what was spent.

## Install

- SKILL.md: [/.well-known/agent-skills/feedmcp-youtube/SKILL.md](https://feedmcp.com/.well-known/agent-skills/feedmcp-youtube/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the YouTube data skill?

Save https://feedmcp.com/.well-known/agent-skills/feedmcp-youtube/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/feedmcp-youtube/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/feedmcp-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/feedmcp-youtube/](https://feedmcp.com/skills/feedmcp-youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
