---
title: "Video transcripts Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Video transcripts Agent Skill: use it when the user wants the spoken content of a video as text, a summary or quotes. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/video-transcripts/"
---
# Video transcripts (Agent Skill)

FeedMCP's Video transcripts Agent Skill: use it when the user wants the spoken content of a video as text, a summary or quotes. Claude, Codex, Cursor and other agents call 8 endpoints step by step. Failed calls are free.

## Typical requests

- What does this YouTube video say? Summarize it
- Turn this TikTok voiceover into text
- What selling points does this ad video mention?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`youtube.videos.transcript.get`](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube transcript | $0.006 |
| [`tiktok.videos.transcript.get`](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok transcript | $0.006 |
| [`instagram.posts.transcript.get`](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram transcript | $0.006 |
| [`x.posts.transcript.get`](https://feedmcp.com/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X video transcript | $0.006 |
| [`linkedin.posts.transcript.get`](https://feedmcp.com/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | LinkedIn video transcript | $0.006 |
| [`reddit.posts.transcript.get`](https://feedmcp.com/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Reddit video transcript | $0.006 |
| [`facebook.posts.transcript.get`](https://feedmcp.com/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Facebook video transcript | $0.006 |
| [`meta.ads.transcript.get`](https://feedmcp.com/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Meta ad transcript | $0.006 |

## Steps

1. Pick the transcript endpoint for the video's platform and pass the video link or ID.
2. If no transcript is returned, the video has no speech or captions; the call is not charged.
3. Summarize, extract key claims or quotes, or translate as the user asked.

## Install

- SKILL.md: [/.well-known/agent-skills/video-transcripts/SKILL.md](https://feedmcp.com/.well-known/agent-skills/video-transcripts/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Video transcripts skill?

Save https://feedmcp.com/.well-known/agent-skills/video-transcripts/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/video-transcripts/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/video-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/video-transcripts/](https://feedmcp.com/skills/video-transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
