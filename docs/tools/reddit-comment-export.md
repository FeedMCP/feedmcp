---
title: "Export Reddit Comments to Excel / CSV (Free, No API Key) | FeedMCP"
description: "Paste a Reddit post link and export the first page of top-level comments free, with text, time, username and score, as Excel, CSV or Markdown. No Reddit app or API key. Sign in to export all top-level comments at $0.006 per page; failed calls are free."
canonical: "https://feedmcp.com/tools/reddit-comment-export/"
---
# Reddit Comment Export (Free)

Paste a Reddit post link and export the first page of top-level comments free, with text, time, username and score, as Excel, CSV or Markdown. No Reddit app or API key. Sign in to export all top-level comments at $0.006 per page; failed calls are free.

Free: the first page of comments. 3 free runs a day per network; anything fetched in the last 24 hours is not counted again.

## What people use it for

- **Product research**: turn “what do you use for X” threads into a list of tools people recommend
- **Voice of customer**: collect complaints about a product in the words people use
- **Ask an AI about a thread**: copy the comments with one click and get a summary with quotes

## Where to copy the link

Open the post and copy its address, or tap Share and then Copy link in the app. Full post links, redd.it short links, the new /s/ share links and post IDs all work.

## Columns in the export

| Column | What it is |
| --- | --- |
| Time | When the comment was posted, in UTC |
| Author | Reddit username; empty when the account was deleted |
| Comment | Original text of the top-level comment |
| Likes | The comment’s score (upvotes minus downvotes) |
| Comment ID | Reddit’s ID for the comment |

## Export all top-level comments

Export page by page in the console at $0.006 per page (about 12 comments). You see the estimate and can set a spending limit first. Sign-up includes $0.10, no card needed.

| Rows | Pages | Cost |
| --- | --- | --- |
| 100 | about 9 | $0.054 |
| 500 | about 42 | $0.252 |
| 1,000 | about 84 | $0.504 |
| 5,000 | about 417 | $2.502 |

## Related endpoints and tools

- [Reddit post comments](https://feedmcp.com/apis/reddit/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.006 per page)
- [Reddit post search](https://feedmcp.com/apis/reddit/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.006 per page)
- [Reddit post details](https://feedmcp.com/apis/reddit/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.006 per page)
- [YouTube comment export](https://feedmcp.com/tools/youtube-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
- [TikTok comment export](https://feedmcp.com/tools/tiktok-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
- [All online tools](https://feedmcp.com/tools/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)

## FAQ

### How do I export a Reddit thread to CSV?

Paste the post link above, click the export button, then Download CSV. The first page of comments is free without an account. For all top-level comments, sign in and export in the console at $0.006 per page.

### Does it include nested replies?

The export covers top-level comments, the direct answers to the post, which is where recommendations and opinions usually are.

### Do I need a Reddit API key?

No. You do not register a Reddit app or log in. Paste a link and download the file. It covers public subreddits.

### How much does a 100-comment thread cost?

About 9 pages, or $0.054. Failed calls are free and there is no subscription.

### Can I search Reddit first and then export?

With the API or MCP you can search posts by keyword, pick the threads that matter and fetch comments for each. An AI assistant can run the whole job for you through MCP.

---

HTML version: https://feedmcp.com/tools/reddit-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools

---

> Live page: [https://feedmcp.com/tools/reddit-comment-export/](https://feedmcp.com/tools/reddit-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
