---
title: "Comment analysis Agent Skill for Claude, Codex & Cursor | FeedMCP"
description: "FeedMCP's Comment analysis Agent Skill: use it when the user gives a post or video link (or ID) on any platform and wants its comments collected, summarized or analyzed. Claude, Codex, Cursor and other agents call 14 endpoints step by step. Failed calls are free."
canonical: "https://feedmcp.com/skills/comment-analysis/"
---
# Comment analysis (Agent Skill)

FeedMCP's Comment analysis Agent Skill: use it when the user gives a post or video link (or ID) on any platform and wants its comments collected, summarized or analyzed. Claude, Codex, Cursor and other agents call 14 endpoints step by step. Failed calls are free.

## Typical requests

- What are people praising and complaining about under this video?
- Export the comments on this post and run sentiment analysis
- What questions do commenters ask most often?

## Endpoints used

| Endpoint | Returns | Price |
| --- | --- | --- |
| [`douyin.videos.comments.list`](https://feedmcp.com/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Douyin video comments | $0.003 |
| [`xiaohongshu.notes.comments.list`](https://feedmcp.com/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Xiaohongshu note comments | $0.03 |
| [`bilibili.videos.comments.list`](https://feedmcp.com/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Bilibili video comments | $0.003 |
| [`weibo.posts.comments.list`](https://feedmcp.com/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Weibo post comments | $0.003 |
| [`kuaishou.videos.comments.list`](https://feedmcp.com/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Kuaishou video comments | $0.003 |
| [`wechat_channels.videos.comments.list`](https://feedmcp.com/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat Channels video comments | $0.03 |
| [`wechat_mp.articles.comments.list`](https://feedmcp.com/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | WeChat article comments | $0.03 |
| [`zhihu.answers.comments.list`](https://feedmcp.com/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Zhihu answer comments | $0.003 |
| [`tiktok.videos.comments.list`](https://feedmcp.com/apis/tiktok/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | TikTok video comments | $0.003 |
| [`youtube.videos.comments.list`](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | YouTube video comments | $0.003 |
| [`instagram.posts.comments.list`](https://feedmcp.com/apis/instagram/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Instagram post comments | $0.006 |
| [`reddit.posts.comments.list`](https://feedmcp.com/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Reddit post comments | $0.006 |
| [`facebook.posts.comments.list`](https://feedmcp.com/apis/facebook/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | Facebook post comments | $0.006 |
| [`x.posts.replies.list`](https://feedmcp.com/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) | X post replies | $0.003 |

## Steps

1. Work out the platform and the post ID from the link. Share links and short links are accepted by most endpoints.
2. Call the matching comments endpoint and page with the returned cursor until you have enough comments (one page is usually about 20).
3. For threads that matter, fetch nested replies with the matching `*.comments.replies.list` endpoint.
4. Group comments into praise, complaints, questions and purchase intent, quote representative comments, and weight by likes.

## Try it without code

[Free online tool →](https://feedmcp.com/tools/douyin-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## Install

- SKILL.md: [/.well-known/agent-skills/comment-analysis/SKILL.md](https://feedmcp.com/.well-known/agent-skills/comment-analysis/SKILL.md)
- MCP server: `https://api.feedmcp.com/mcp`
- [All skills](https://feedmcp.com/skills/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)

## FAQ

### How do I install the Comment analysis skill?

Save https://feedmcp.com/.well-known/agent-skills/comment-analysis/SKILL.md into your agent's skills folder (for Claude Code: ~/.claude/skills/comment-analysis/SKILL.md) and connect the FeedMCP MCP server at https://api.feedmcp.com/mcp. Clients that support Agent Skills discovery can read https://feedmcp.com/.well-known/agent-skills/index.json.

### What does it cost to use this skill?

The skill is free. You pay only for the endpoint calls it makes, priced in the table above, and failed calls are free. New accounts get $0.10 free credit, no card required.

---

HTML version: https://feedmcp.com/skills/comment-analysis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills

---

> Live page: [https://feedmcp.com/skills/comment-analysis/](https://feedmcp.com/skills/comment-analysis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-skills)
