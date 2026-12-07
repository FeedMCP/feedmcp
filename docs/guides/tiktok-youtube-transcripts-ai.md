---
title: "Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs | FeedMCP"
description: "One $0.006 transcript schema across 7 platforms—ready for LLM summarization and RAG without cloud-IP blocking."
canonical: "https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/"
---
[Guides](../guides.md)


# Extract video transcripts from YouTube, TikTok, Instagram, X & Meta Ads for LLMs

FeedMCP gives **YouTube, TikTok, Instagram, X, LinkedIn, Reddit and Meta ads** one `$0.006/call` transcript schema with full `text` and timestamped `segments`. Missing transcripts or videos over the 2-minute AI-transcription cap are free.

## Endpoints used

| Endpoint | Path | Price |
| --- | --- | --- |
| [YouTube transcript](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/youtube/videos/transcript/get` | $0.006 |
| [TikTok transcript](https://feedmcp.com/apis/tiktok/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/tiktok/videos/transcript/get` | $0.006 |
| [Instagram transcript](https://feedmcp.com/apis/instagram/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/instagram/posts/transcript/get` | $0.006 |
| [X video transcript](https://feedmcp.com/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/x/posts/transcript/get` | $0.006 |
| [Meta ad transcript](https://feedmcp.com/apis/meta/ads/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) | `GET /v1/meta/ads/transcript/get` | $0.006 |

## Steps

### 1. Pick the platform transcript endpoint

All 7 endpoints share the exact same response shape, so one parser handles every platform.

### 2. Request full text and timed segments

Pass the video URL/ID with `X-Max-Price: 0.006` to receive `data.item.text` and `data.item.segments`.

### 3. Handle `not_found` and `video_too_long` gracefully

Both return `charged: false`—skip cleanly instead of retrying in a loop.

## Complete code

```javascript
const API = "https://api.feedmcp.com";
const endpoints = {
  youtube: "/v1/youtube/videos/transcript/get",
  tiktok: "/v1/tiktok/videos/transcript/get",
  instagram: "/v1/instagram/posts/transcript/get",
  x: "/v1/x/posts/transcript/get",
  meta: "/v1/meta/ads/transcript/get",
};

export async function getTranscript(platform, id) {
  const url = new URL(API + endpoints[platform]);
  url.searchParams.set("id", id);
  const res = await fetch(url, {
    headers: {
      Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}`,
      "X-Max-Price": "0.006",
    },
  });
  const body = await res.json();
  if (body.code !== "ok") return null; // not_found / video_too_long are never charged
  return body.data.item;
}
```

## Cost estimate

Transcribing 50 competitor videos or Meta ads costs just **$0.30** total—ideal for bulk hook analysis in an LLM.

## Questions

### How much does it cost to run this guide?

Transcribing 50 competitor videos or Meta ads costs just **$0.30** total—ideal for bulk hook analysis in an LLM.

### Can I do this without writing code?

Yes. Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) in Claude, Cursor or Cherry Studio and run the same workflow in plain language.

## More guides

- [Xiaohongshu (RedNote) API in Python (2026): No Cookies](https://feedmcp.com/guides/xiaohongshu-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Python guide: Douyin trending, video comments and Xingtu creator rates](https://feedmcp.com/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Python guide: fetch WeChat Official Account articles, stats and comments](https://feedmcp.com/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Monitor competitor ads across Meta, Google, LinkedIn & TikTok in one script](https://feedmcp.com/guides/competitor-ad-library-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Mine product pain points across TikTok, Reddit, Xiaohongshu & Douyin with MCP](https://feedmcp.com/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Low-cost X (Twitter) monitoring with per-item pricing ($0.0003/item)](https://feedmcp.com/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
- [Production guardrails for AI agents: spend caps, X-Max-Price & idempotency](https://feedmcp.com/guides/ai-agent-cost-control/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)

---

HTML version: https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides

---

> Live page: [https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-guides)
