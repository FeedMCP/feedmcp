---
title: "Video Transcript & Subtitle Extraction API（8 endpoints，$0.006 and up） | FeedMCP"
description: "Extract plain-text transcripts and timestamped subtitles from TikTok, YouTube, Instagram Reels, X, Reddit, LinkedIn and Meta Ad videos without downloading video files."
canonical: "https://feedmcp.com/roles/transcripts/"
---
[Data APIs](../apis.md) / [By data type](../roles.md)


# Video Transcript & Subtitle Extraction API

The fastest, lowest-token way for an AI agent to analyze a video is reading its transcript. FeedMCP provides 7 unified video transcript endpoints returning full `text` and timestamped `segments` at **$0.006/call**, with zero charge if no transcript is available.

## All 8 endpoints and prices

| Platform | Endpoint | ID | Price |
| --- | --- | --- | --- |
| [YouTube](https://feedmcp.com/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | [YouTube transcript](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | `youtube.videos.transcript.get` | $0.006 |
| [TikTok](https://feedmcp.com/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | [TikTok transcript](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | `tiktok.videos.transcript.get` | $0.006 |
| [Instagram](https://feedmcp.com/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | [Instagram transcript](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | `instagram.posts.transcript.get` | $0.006 |
| [X (Twitter)](https://feedmcp.com/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | [X video transcript](https://feedmcp.com/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | `x.posts.transcript.get` | $0.006 |
| [LinkedIn](https://feedmcp.com/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | [LinkedIn video transcript](https://feedmcp.com/apis/linkedin/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | `linkedin.posts.transcript.get` | $0.006 |
| [Reddit](https://feedmcp.com/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | [Reddit video transcript](https://feedmcp.com/apis/reddit/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | `reddit.posts.transcript.get` | $0.006 |
| [Meta Ad Library](https://feedmcp.com/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | [Meta ad transcript](https://feedmcp.com/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | `meta.ads.transcript.get` | $0.006 |
| [Facebook](https://feedmcp.com/apis/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | [Facebook video transcript](https://feedmcp.com/apis/facebook/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) | `facebook.posts.transcript.get` | $0.006 |

## Ask your AI via MCP

With the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) (`https://api.feedmcp.com/mcp`) connected in Claude Code, Cursor or Windsurf, ask:

> Extract the transcripts of these 5 viral TikTok and YouTube videos and break down their opening 3-second hooks and script structure

## Questions

### Which platforms are covered by the Video Transcript & Subtitle Extraction API, and how much does it cost?

Covers **8 normalized endpoints** starting at **$0.006 per call** with no subscription and failed calls free. New accounts get $0.10 free trial credit.

### Do all platforms return the same JSON field structure?

Yes. FeedMCP normalizes every platform into shared [standard objects](https://feedmcp.com/docs/objects/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles), so your code or AI agent uses one parser across all platforms.

## Other data capabilities

- [Cross-Platform Social Media Comments & Replies API](https://feedmcp.com/roles/comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles)
- [Real-Time Trending Topics & Search Index API](https://feedmcp.com/roles/trends/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles)
- [Cross-Platform Ad Library API (Meta, Google, TikTok & LinkedIn)](https://feedmcp.com/roles/ads/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles)
- [Creator Marketing & Influencer Rate Card API (Douyin Xingtu & Xiaohongshu PGY)](https://feedmcp.com/roles/creators/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles)
- [Multi-Platform Social Media Search & Brand Mention API](https://feedmcp.com/roles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles)
- [E-commerce Product & Buyer Review API (Amazon, Walmart, Shopify, AliExpress, eBay, TikTok Shop, JD.com, 1688 & More)](https://feedmcp.com/roles/ecommerce/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles)

---

HTML version: https://feedmcp.com/roles/transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles

---

> Live page: [https://feedmcp.com/roles/transcripts/](https://feedmcp.com/roles/transcripts/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-roles)
