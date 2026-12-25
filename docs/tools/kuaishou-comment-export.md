---
title: "Kuaishou Comment Exporter (Free): Export Video Comments to Excel / CSV | FeedMCP"
description: "Paste a Kuaishou video link or the text you get from Share and export the first 20 comments free, with text, time, commenter, likes and reply count, as Excel, CSV or Markdown. No Kuaishou login. Sign in to export every comment and reply at $0.003 per page of about 20; failed calls are free."
canonical: "https://feedmcp.com/tools/kuaishou-comment-export/"
---
# Kuaishou Comment Export (Free)

Paste a Kuaishou video link or the text you get from Share and export the first 20 comments free, with text, time, commenter, likes and reply count, as Excel, CSV or Markdown. No Kuaishou login. Sign in to export every comment and reply at $0.003 per page of about 20; failed calls are free.

Free: the first 20 comments. 3 free runs a day per network; anything fetched in the last 24 hours is not counted again.

## What people use it for

- **Check feedback under sales videos**: buyers talk about price, delivery and quality in the comments
- **Find topics and questions**: sort by likes and replies to see what people discuss most
- **Vet creators**: see whether the comments are real discussion or just emoji and slogans

## Where to copy the link

In the Kuaishou app, tap Share, then Copy link, and paste the whole text; the tool finds the v.kuaishou.com link inside. On the website, copy the video page address. Video IDs starting with 3x work too.

## Columns in the export

| Column | What it is |
| --- | --- |
| Time | UTC on this page |
| Author | Kuaishou display name |
| Comment | Original text, emoji included |
| Likes, Replies | Likes on the comment and how many replies it has |
| Comment ID | Use it to fetch the replies under a comment |

## Export every comment and reply under this video

Export page by page in the console at $0.003 per page (about 20 comments); replies cost $0.003 per page. You see the estimate and can set a spending limit first. Sign-up includes $0.10, no card needed.

| Rows | Pages | Cost |
| --- | --- | --- |
| 100 | about 5 | $0.015 |
| 500 | about 25 | $0.075 |
| 1,000 | about 50 | $0.15 |
| 5,000 | about 250 | $0.75 |

## Related endpoints and tools

- [Kuaishou video comments](https://feedmcp.com/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.003 per page)
- [Kuaishou comment replies](https://feedmcp.com/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.003 per page)
- [Kuaishou account videos](https://feedmcp.com/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.03 per page)
- [Kuaishou trending and 90-day history (free)](https://feedmcp.com/tools/hot-search/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
- [All online tools](https://feedmcp.com/tools/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)

## FAQ

### How do I export Kuaishou comments to Excel?

Paste the video’s share link above, click the export button, then Download Excel. The first 20 comments are free. For all of them, sign in, choose how many you want in the console and export at $0.003 per page.

### How much does it cost to export 1,000 Kuaishou comments?

About 50 pages, or $0.15, at $0.003 per page of about 20. Replies are billed separately at $0.003 per page. Failed calls are free and there is no subscription.

### Do I need a Kuaishou account?

No. You only paste a link; there is no login and no cookie, so your account is not involved. It covers public comments on public videos.

### Can I export comments for every video of an account?

Yes, with the API or MCP: list the account’s videos to get their IDs, then fetch comments for each. The web export in the console handles one video at a time.

---

HTML version: https://feedmcp.com/tools/kuaishou-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools

---

> Live page: [https://feedmcp.com/tools/kuaishou-comment-export/](https://feedmcp.com/tools/kuaishou-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
