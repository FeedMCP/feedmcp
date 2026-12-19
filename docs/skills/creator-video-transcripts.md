---
title: "Creator video transcripts Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Creator video transcripts Agent Skill: use it when the user wants the spoken content of many recent videos from one creator. Claude, Codex, Cursor and other agents call 6 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/creator-video-transcripts/"
---
# Creator video transcripts (Agent Skill)

FeedMCP's Creator video transcripts Agent Skill: use it when the user wants the spoken content of many recent videos from one creator. Claude, Codex, Cursor and other agents call 6 endpoints step by step. Failed calls are free.

## Typical requests

- What did this YouTuber talk about in their last 10 videos?
- Turn this TikTok creator's voiceovers into a document
- Which points does this creator keep repeating?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`youtube.channels.videos.list`](https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube channel videos | $0.003 |
| [`tiktok.users.videos.list`](https://feedmcp.com/apis/tiktok/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok account videos | $0.003 |
| [`instagram.users.posts.list`](https://feedmcp.com/apis/instagram/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram account posts | $0.006 |
| [`youtube.videos.transcript.get`](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube transcript | $0.006 |
| [`tiktok.videos.transcript.get`](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok transcript | $0.006 |
| [`instagram.posts.transcript.get`](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram transcript | $0.006 |

## Steps

1. List the creator's recent videos and pick the number the user asked for.
2. Fetch a transcript for each one; skip videos with none (not charged).
3. Merge into one document with titles and dates, then summarize recurring themes.

## Install

- SKILL.md: [/.well-known/agent-skills/creator-video-transcripts/SKILL.md](https://feedmcp.com/.well-known/agent-skills/creator-video-transcripts/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Creator video transcripts skill?

Save https://feedmcp.com/.well-known/agent-skills/creator-video-transcripts/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/creator-video-transcripts/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/creator-video-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/creator-video-transcripts/](https://feedmcp.com/skills/creator-video-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
