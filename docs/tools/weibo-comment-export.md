---
title: "Weibo Comment Exporter (Free): Export Post Comments to Excel / CSV | FeedMCP"
description: "Paste a Weibo post link and export the first 20 comments free, with text, time, commenter, likes and reply count, as Excel, CSV or Markdown. No Weibo login. Sign in to export every comment and reply at $0.003 per page of about 20; failed calls are free."
canonical: "https://feedmcp.com/tools/weibo-comment-export/"
---
# Weibo Comment Export (Free)

Paste a Weibo post link and export the first 20 comments free, with text, time, commenter, likes and reply count, as Excel, CSV or Markdown. No Weibo login. Sign in to export every comment and reply at $0.003 per page of about 20; failed calls are free.

Free: the first 20 comments. 3 free runs a day per network; anything fetched in the last 24 hours is not counted again.

## What people use it for

- **Read the room under a trending post**: sort by likes and the top comments show the main opinions
- **Review brand posts and campaigns**: sort comments into praise, questions and complaints
- **Research and coursework**: raw comments with timestamps and likes; the signed-in export can leave out names and user IDs

## Where to copy the link

On desktop, click the post’s timestamp to open the post on its own page and copy the address. On mobile, open the post menu and choose Copy link. Links from weibo.com and m.weibo.cn work, and so do numeric post IDs.

## Columns in the export

| Column | What it is |
| --- | --- |
| Time | UTC on this page |
| Author | Weibo display name |
| Comment | Original text, emoji included |
| Likes, Replies | Likes on the comment and how many replies it has |
| Comment ID | Use it to fetch the replies under a comment |

## Export every comment and reply under this post

Export page by page in the console at $0.003 per page (about 20 comments); replies cost $0.003 per page. You see the estimate and can set a spending limit first. Sign-up includes $0.10, no card needed.

| Rows | Pages | Cost |
| --- | --- | --- |
| 100 | about 5 | $0.015 |
| 500 | about 25 | $0.075 |
| 1,000 | about 50 | $0.15 |
| 5,000 | about 250 | $0.75 |

## Related endpoints and tools

- [Weibo post comments](https://feedmcp.com/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.003 per page)
- [Weibo comment replies](https://feedmcp.com/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.003 per page)
- [Weibo keyword search](https://feedmcp.com/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.003 per page)
- [Weibo hot search and 90-day history (free)](https://feedmcp.com/tools/hot-search/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
- [All online tools](https://feedmcp.com/tools/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)

## FAQ

### How much does it cost to export 1,000 Weibo comments?

About 50 pages, or $0.15. Comments cost $0.003 per page of about 20. Replies are billed separately at $0.003 per page. Failed calls are free and there is no subscription.

### Do I need a Weibo account or cookies?

No. Paste a link in the browser; there is nothing to install and no cookie to share. It covers public comments on public posts.

### Why is the export smaller than the comment count on Weibo?

Weibo’s count includes replies, and can include deleted, hidden or friends-only comments. Tick “Include replies” to fetch replies too. Comments that Weibo does not show publicly cannot be exported.

### Can I export comments from many posts at once?

The console handles one post at a time. For a batch, use the API or MCP: get post IDs from keyword search or an account’s posts, then fetch comments for each one with the same balance.

---

HTML version: https://feedmcp.com/tools/weibo-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools

---

> Live page: [https://feedmcp.com/tools/weibo-comment-export/](https://feedmcp.com/tools/weibo-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
