---
title: "Export YouTube Comments to Excel / CSV (Free, No API Key) | FeedMCP"
description: "Paste a YouTube video or Shorts link and export the first 20 comments free, with text, author, likes and reply count, as Excel, CSV or Markdown. No login and no Google API key. Sign in to export every comment and reply at $0.003 per page of about 20; failed calls are free."
canonical: "https://feedmcp.com/tools/youtube-comment-export/"
---
# YouTube Comment Export (Free)

Paste a YouTube video or Shorts link and export the first 20 comments free, with text, author, likes and reply count, as Excel, CSV or Markdown. No login and no Google API key. Sign in to export every comment and reply at $0.003 per page of about 20; failed calls are free.

Free: the first 20 comments. 3 free runs a day per network; anything fetched in the last 24 hours is not counted again.

## What people use it for

- **Audience research**: find out what viewers of a competitor’s video want, dislike or keep asking
- **Content ideas**: sort by likes and turn the top questions into your next video
- **Sponsorship checks**: read what the audience says before you pay for a placement

## Where to copy the link

Copy the address from the browser, or tap Share and then Copy link in the app. Links from youtube.com/watch, youtu.be and Shorts work, and so does the 11-character video ID.

## Columns in the export

| Column | What it is |
| --- | --- |
| Time | YouTube shows comments as “2 weeks ago”, so the date is worked out from that and is approximate |
| Author | Channel handle of the commenter |
| Comment | Original text, emoji included |
| Likes, Replies | Likes on the comment and how many replies it has |
| Comment ID | Handy for removing duplicates when you export again |

## Export every comment and reply

Export page by page in the console at $0.003 per page (about 20 comments); replies cost $0.003 per page. Choose top or newest first, see the estimate and set a spending limit. Sign-up includes $0.10, no card needed.

| Rows | Pages | Cost |
| --- | --- | --- |
| 100 | about 5 | $0.015 |
| 500 | about 25 | $0.075 |
| 1,000 | about 50 | $0.15 |
| 5,000 | about 250 | $0.75 |

## Related endpoints and tools

- [YouTube video comments](https://feedmcp.com/apis/youtube/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.003 per page)
- [YouTube comment replies](https://feedmcp.com/apis/youtube/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.003 per page)
- [YouTube video search](https://feedmcp.com/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.003 per page)
- [TikTok comment export](https://feedmcp.com/tools/tiktok-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
- [Reddit comment export](https://feedmcp.com/tools/reddit-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
- [All online tools](https://feedmcp.com/tools/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)

## FAQ

### How do I export YouTube comments to Excel?

Paste the video link above, click the export button, then Download Excel. The first 20 comments are free without an account. To get all of them, sign in, choose how many you want in the console and export at $0.003 per page of about 20.

### Do I need a YouTube Data API key?

No. The tool runs on our side, so there is no Google Cloud project to create and no daily quota to manage.

### How much does it cost to export 1,000 YouTube comments?

About 50 pages, or $0.15. Replies are billed separately at $0.003 per page. Failed calls are free and there is no subscription.

### Can I export comments from someone else’s video?

Yes, as long as the video is public and comments are turned on. Private videos and videos with comments disabled have nothing to export.

### Can I do this for a whole channel?

With the API or MCP: list the channel’s videos, then fetch comments for each ID. An AI assistant such as Claude or Cursor can run both steps through MCP.

---

HTML version: https://feedmcp.com/tools/youtube-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools

---

> Live page: [https://feedmcp.com/tools/youtube-comment-export/](https://feedmcp.com/tools/youtube-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
