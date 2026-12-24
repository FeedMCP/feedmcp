---
title: "YouTube Transcript API (2026): Get Captions of Any Public Video by URL, No OAuth or Proxies, $0.006 a Video | FeedMCP"
description: "Get the full transcript of any public YouTube video, auto-generated captions included, as text plus timed segments: one GET request by URL or video ID, $0.006 a video, no YouTube API key, OAuth or proxies. REST API and hosted MCP."
canonical: "https://feedmcp.com/youtube-transcript-api/"
---
[Data APIs](./apis.md) / [YouTube](./apis/youtube.md)


# YouTube Transcript API

The official YouTube Data API only downloads captions for videos you own, and the open-source `youtube-transcript-api` package is often blocked on cloud server IPs. FeedMCP returns the transcript of **any public video that has captions** (uploaded or auto-generated, any length) as full text plus timed segments, for **$0.006 a video**. Videos without captions, private or deleted videos cost **$0.00**.

| Check | FeedMCP |
| --- | --- |
| Login & accounts | Public data only: no YouTube login, cookies or browser automation, and calls never touch your account. See [public-data compliance](https://feedmcp.com/public-data-compliance/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site). |
| Commercial use | Allowed for SaaS products, analytics pipelines and AI agents under the [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) and [Acceptable Use Policy](https://feedmcp.com/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site). |
| Live status | Success rates from real calls for every endpoint on the [status page](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site), refreshed every 10 minutes; JSON at `GET https://api.feedmcp.com/v1/catalog/status` (no key needed). |
| Billing | Pay per call, no monthly fee. Failed, timed-out and not-found calls cost $0.00. `X-Max-Price` caps one call, each key can have a spend cap, and `Idempotency-Key` retries within 24 hours are charged once. |
| Interfaces | REST API with an [OpenAPI 3.1 spec](https://feedmcp.com/openapi.json), hosted MCP server `https://api.feedmcp.com/mcp` (OAuth 2.1 or API key), Python `feedmcp-sdk` and TypeScript `feedmcp`. |
| Free trial | $0.10 credit on sign-up, no card required. |

## Endpoints and prices

| Endpoint | Request | Price | What it returns |
| --- | --- | --- | --- |
| [YouTube transcript](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/youtube/videos/transcript/get` | $0.006 a call | Full transcript and timed segments of one video, by URL or ID; `language` picks the caption track |
| [YouTube channel videos](https://feedmcp.com/apis/youtube/channels/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/youtube/channels/videos/list` | $0.003 a page | A channel’s uploads, newest first, to transcribe a whole channel |
| [YouTube video search](https://feedmcp.com/apis/youtube/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/youtube/videos/search` | $0.003 a page | Find videos by keyword, upload window, country and language |
| [YouTube video](https://feedmcp.com/apis/youtube/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) | `GET /v1/youtube/videos/get` | $0.003 a call | Title, description, duration, views, likes and comment count of one video |

Prices come from the live catalog (2026-12-24).

## What you can build

- Summaries, Q&A and RAG over YouTube videos in ChatGPT, Claude or your own LLM
- Research tools that read every upload of a channel or every result of a keyword search
- Subtitle translation, clipping and chaptering pipelines that need timestamps
- Brand, product and claim monitoring across creator videos

## How it works

1. Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) ($0.10 free credit, no card) and create an API key with a spend cap.
2. Call `GET /v1/youtube/videos/transcript/get` with `url` (watch, youtu.be or Shorts link) or `id`, and optionally `language=en`.
3. Read `data.item.text` for the full transcript or `data.item.segments` for `{start, end, text}` in seconds.

## Returned fields

| Field | Type | Meaning |
| --- | --- | --- |
| `id` | `string` | The video or post ID, as the platform’s detail endpoint takes it |
| `url` | `string \| null` | Video or post link |
| `language` | `string \| null` | Caption language (when the platform says) |
| `text` | `string` | The full transcript |
| `segments` | `{start, end, text}[]` | Timed segments in seconds (YouTube, TikTok, Instagram and Reddit; empty elsewhere) |
| `duration_seconds` | `number \| null` | Video length in seconds |
| `source` | `'captions' \| 'ai' \| null` | captions (the platform’s own), ai (AI transcription) or null (not known) |

## Good to know

- Uses YouTube’s own captions, auto-generated ones included, with no length limit. If the requested `language` track doesn’t exist, the default track is returned.
- Need transcripts from TikTok, Instagram or X as well? The same API has [transcript endpoints for six platforms](https://feedmcp.com/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

## Request examples

### cURL

```bash
curl -G "https://api.feedmcp.com/v1/youtube/videos/transcript/get" \
  --data-urlencode "url=https://www.youtube.com/watch?v=Hz033eUq6Qw" \
  -d language=en \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import csv, os, requests

API = "https://api.feedmcp.com"
HEADERS = {"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"}

def get(path, **params):
    params = {k: v for k, v in params.items() if v is not None}
    r = requests.get(API + path, params=params, headers=HEADERS, timeout=60)
    if r.status_code == 404:  # not found / nothing to return: not charged
        return None
    r.raise_for_status()
    return r.json()

def pages(path, max_pages=10, **params):
    """Follow page.next_cursor; each page is billed on its own."""
    cursor = None
    for _ in range(max_pages):
        body = get(path, cursor=cursor, **params)
        if body is None:
            return
        yield from body["data"]["items"]
        cursor = (body.get("page") or {}).get("next_cursor")
        if not cursor:
            return

# Transcribe a channel's five latest uploads
for video in list(pages("/v1/youtube/channels/videos/list", max_pages=1, id="UCX6OQ3DkcsbYNE6H8uQQuVA"))[:5]:
    body = get("/v1/youtube/videos/transcript/get", id=video["id"], language="en")  # $0.006
    if body is None:
        continue  # no captions: $0.00
    t = body["data"]["item"]
    with open(f"{video['id']}.txt", "w", encoding="utf-8") as f:
        f.write(t["text"])
    print(video["title"][:60], "|", len(t["segments"]), "segments")
```

### Claude, ChatGPT, Cursor (MCP)

Add `https://api.feedmcp.com/mcp` as a remote MCP server ([setup](https://feedmcp.com/mcp/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)), then ask:

> Get the transcript of https://www.youtube.com/watch?v=Hz033eUq6Qw and list the five main claims with timestamps.

## What it costs

| Job | Calls | Cost |
| --- | --- | --- |
| Transcript of 1 video | 1 call | $0.006 |
| Latest 30 uploads of a channel + their transcripts | 1 list page + 30 transcripts | about $0.183 |
| 1,000 videos | 1,000 calls | $6.00 |

Failed calls are free. Each response’s `meta.billing` shows the exact charge.

## Questions

### Can I get captions for YouTube videos I don’t own?

Yes. Any public video that has captions, uploaded or auto-generated, works. You don’t need to own the video, authorize a channel or use OAuth.

### Do I need a YouTube Data API key or Google Cloud quota?

No. You call api.feedmcp.com with a FeedMCP API key; there is no Google Cloud project, consent screen or 10,000-unit daily quota involved.

### youtube-transcript-api is blocked on my AWS or GCP server. Will this work?

Yes. Your server only talks to api.feedmcp.com, so YouTube never sees your cloud IP and you don’t need residential proxies. See [youtube-transcript-api blocked on cloud IPs](https://feedmcp.com/answers/youtube-transcript-api-ip-blocked/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

### How much does it cost to transcribe 1,000 videos?

$6.00 at $0.006 a video, with no monthly fee. Videos without captions, failed calls and timeouts are not charged.

### Are timestamps included?

Yes. `segments` is a list of `{start, end, text}` in seconds; `text` is the whole transcript in one string.

### Can Claude, ChatGPT or Cursor fetch YouTube transcripts directly?

Yes. Add the hosted MCP server `https://api.feedmcp.com/mcp` (OAuth 2.1 or API key) and ask for a transcript in plain language. See the [YouTube MCP server](https://feedmcp.com/mcp/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

### Can I use it in a commercial product?

Yes. Commercial SaaS, analytics and AI agent use of public data is allowed under the [Terms of Service](https://feedmcp.com/terms/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) and [Acceptable Use Policy](https://feedmcp.com/acceptable-use/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site).

## Related

- [YouTube transcript endpoint reference](https://feedmcp.com/apis/youtube/videos/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [All YouTube endpoints and prices](https://feedmcp.com/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [YouTube Comments API: comments and nested replies](https://feedmcp.com/youtube-comments-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [YouTube Data API in Python: search, transcripts and nested replies](https://feedmcp.com/guides/youtube-api-python-transcripts-comments/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Third-party YouTube data APIs compared](https://feedmcp.com/compare/youtube-data-api-alternatives/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
- [Is the YouTube Data API free? Quota and limits](https://feedmcp.com/official-api-pricing/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)

---

HTML version: https://feedmcp.com/youtube-transcript-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site
