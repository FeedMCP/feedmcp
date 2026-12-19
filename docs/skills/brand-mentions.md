---
title: "Brand mentions Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Brand mentions Agent Skill: use it when the user wants to find and summarize posts that mention a brand, product or keyword across several platforms. Claude, Codex, Cursor and other agents call 11 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/brand-mentions/"
---
# Brand mentions (Agent Skill)

FeedMCP's Brand mentions Agent Skill: use it when the user wants to find and summarize posts that mention a brand, product or keyword across several platforms. Claude, Codex, Cursor and other agents call 11 endpoints step by step. Failed calls are free.

## Typical requests

- What are people saying about our brand across platforms?
- Search discussions of this product name on Xiaohongshu, Douyin and Weibo
- Is any negative content about us spreading?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`search.posts`](https://feedmcp.com/social-listening-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills#cross-platform-search) | One keyword searched on many platforms, merged into one list | sum of the platforms searched (up to 16); only successful platforms are charged |
| [`xiaohongshu.notes.search`](https://feedmcp.com/apis/xiaohongshu/notes/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu note search | $0.04 |
| [`douyin.videos.search`](https://feedmcp.com/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin video search | $0.03 |
| [`weibo.posts.search`](https://feedmcp.com/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo realtime search | $0.003 |
| [`wechat_mp.articles.search`](https://feedmcp.com/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat article search | $0.03 |
| [`bilibili.videos.search`](https://feedmcp.com/apis/bilibili/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili video search | $0.003 |
| [`zhihu.posts.search`](https://feedmcp.com/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu search | $0.003 |
| [`x.posts.search`](https://feedmcp.com/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X post search | $0.01 |
| [`reddit.posts.search`](https://feedmcp.com/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Reddit post search | $0.006 |
| [`tiktok.videos.search`](https://feedmcp.com/apis/tiktok/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok video search | $0.003 |
| [`youtube.videos.search`](https://feedmcp.com/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube video search | $0.003 |

## Steps

1. Start with `search.posts` to search many platforms in one call and see where the brand is discussed.
2. Go deeper on the platforms with the most hits using their own search endpoints.
3. For the most engaged posts, pull comments to see the real sentiment, not just the post text.
4. Report volume by platform, main themes, positive versus negative examples, and any post spreading fast.

## Install

- SKILL.md: [/.well-known/agent-skills/brand-mentions/SKILL.md](https://feedmcp.com/.well-known/agent-skills/brand-mentions/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Brand mentions skill?

Save https://feedmcp.com/.well-known/agent-skills/brand-mentions/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/brand-mentions/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/brand-mentions/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/brand-mentions/](https://feedmcp.com/skills/brand-mentions/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
