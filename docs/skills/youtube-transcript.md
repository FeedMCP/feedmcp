---
title: "YouTube transcripts and video data Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's YouTube transcripts and video data Agent Skill: use it when the user wants a YouTube video's transcript, or data on YouTube videos and channels. Claude, Codex, Cursor and other agents call 6 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/youtube-transcript/"
---
# YouTube transcripts and video data (Agent Skill)

FeedMCP's YouTube transcripts and video data Agent Skill: use it when the user wants a YouTube video's transcript, or data on YouTube videos and channels. Claude, Codex, Cursor and other agents call 6 endpoints step by step. Failed calls are free.

## Typical requests

- Get the transcript of this YouTube video
- Summarize what this YouTube video covers
- How are this channel's recent videos performing?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`youtube.videos.transcript.get`](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube transcript | $0.006 |
| [`youtube.videos.get`](https://feedmcp.com/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube video | $0.003 |
| [`youtube.videos.search`](https://feedmcp.com/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube video search | $0.003 |
| [`youtube.videos.comments.list`](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube video comments | $0.003 |
| [`youtube.channels.get`](https://feedmcp.com/apis/youtube/channels/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube channel | $0.003 |
| [`youtube.channels.videos.list`](https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube channel videos | $0.003 |

## Steps

1. Pass the video link or 11-character ID to the transcript endpoint.
2. Fetch video detail for title, views and publish date if needed.
3. Summarize, quote or translate the transcript as asked.

## Install

- SKILL.md: [/.well-known/agent-skills/youtube-transcript/SKILL.md](https://feedmcp.com/.well-known/agent-skills/youtube-transcript/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the YouTube transcripts and video data skill?

Save https://feedmcp.com/.well-known/agent-skills/youtube-transcript/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/youtube-transcript/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/youtube-transcript/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/youtube-transcript/](https://feedmcp.com/skills/youtube-transcript/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
