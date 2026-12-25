---
title: "WeChat Channels Comment Exporter (Free): Export Video Comments to Excel | FeedMCP"
description: "Copy a Channels video link in WeChat and paste it here to export the first 20 comments free, with text, time, commenter, likes and reply count, as Excel, CSV or Markdown. No WeChat login. Sign in to export every comment at $0.03 per page of about 20; failed calls are free."
canonical: "https://feedmcp.com/tools/wechat-channels-comment-export/"
---
# WeChat Channels Comment Export (Free)

Copy a Channels video link in WeChat and paste it here to export the first 20 comments free, with text, time, commenter, likes and reply count, as Excel, CSV or Markdown. No WeChat login. Sign in to export every comment at $0.03 per page of about 20; failed calls are free.

Free: the first 20 comments. 3 free runs a day per network; anything fetched in the last 24 hours is not counted again.

## What people use it for

- **See what a competitor’s audience asks**: price, stores and how to buy, ready to turn into topics and replies
- **Review a campaign video**: save its comments to a sheet and split them into praise, questions and complaints
- **Judge a creator’s engagement**: comment text tells you more than the like count

## Where to copy the link

Open the video in WeChat, tap Share, then Copy link. You get a link starting with https://weixin.qq.com/sph/; pasting it with the surrounding text is fine. Numeric video IDs work too.

## Columns in the export

| Column | What it is |
| --- | --- |
| Time | UTC on this page |
| Author | Display name on WeChat or Channels |
| Comment | Original text, emoji included |
| Likes, Replies | Likes on the comment and how many replies it has |
| Comment ID | Use it to fetch replies through the API |

## Export every comment under this video

Export page by page in the console at $0.03 per page (about 20 comments). You see the estimate and can set a spending limit first. Sign-up includes $0.10, no card needed.

| Rows | Pages | Cost |
| --- | --- | --- |
| 100 | about 5 | $0.15 |
| 500 | about 25 | $0.75 |
| 1,000 | about 50 | $1.50 |
| 5,000 | about 250 | $7.50 |

## Related endpoints and tools

- [Channels video comments](https://feedmcp.com/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.03 per page)
- [Channels comment replies](https://feedmcp.com/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.025 per page)
- [Channels video search](https://feedmcp.com/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) ($0.03 per page)
- [WeChat Channels video export](https://feedmcp.com/tools/wechat-channels-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
- [WeChat article export](https://feedmcp.com/tools/wechat-article-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
- [All online tools](https://feedmcp.com/tools/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)

## FAQ

### Can WeChat Channels comments be exported?

Yes. Paste the video’s share link above to export the first 20 comments free. After signing in you can export all of them at $0.03 per page of about 20. The video has to be public, but it does not have to be yours.

### Where do I copy a Channels video link?

Open the video in WeChat, tap Share and choose Copy link. The link starts with https://weixin.qq.com/sph/. Paste the whole text and the tool works out which video it is.

### How much does it cost to export 500 Channels comments?

About 25 pages, or $0.75, at $0.03 per page of about 20. Failed calls are free and there is no subscription.

### Can I get the replies under a comment?

Yes, through the API: pass the comment ID and video ID to the Channels comment replies endpoint at $0.025 per page. The Replies column shows which comments have a thread.

---

HTML version: https://feedmcp.com/tools/wechat-channels-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools

---

> Live page: [https://feedmcp.com/tools/wechat-channels-comment-export/](https://feedmcp.com/tools/wechat-channels-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-tools)
