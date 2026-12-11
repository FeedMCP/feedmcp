---
title: "Pinterest API: 3 endpoints, pay per call | FeedMCP"
description: "Pinterest data API: posts and search, from $0.004 a call."
canonical: "https://feedmcp.com/apis/pinterest/"
---
[Data APIs](../apis.md) / Pinterest


# Pinterest data API

Call 3 public Pinterest endpoints over one unified REST API and hosted MCP server — covering posts and search from **$0.004/call**, pay per call with no subscription and **$0.00 charged on failures**. No Pinterest account, cookies or scraper maintenance needed; sign up for **$0.10** free trial credit, connect via [OAuth MCP](https://feedmcp.com/mcp/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) or check [live status](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis).

## The 3 endpoints

### Posts (3)

| Endpoint | What you get | Per call |
| --- | --- | --- |
| [Pinterest search](https://feedmcp.com/apis/pinterest/pins/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | Search pins by keyword: title, description, image and pinner, page by page | $0.004 |
| [Pinterest pin](https://feedmcp.com/apis/pinterest/pins/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | One pin: title, description, image, outbound link, pinner, saves, repins, comments and shares | $0.004 |
| [Pinterest board pins](https://feedmcp.com/apis/pinterest/boards/pins/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) | A board's pins: title, description, image, pinner and saves, page by page | $0.004 |

## Use it in your AI

With the [MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) installed (see the [Pinterest MCP server guide](https://feedmcp.com/mcp/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)), you can say:

- "Put the numbers for this Pinterest post in a table."
- "How did this Pinterest account's last 10 posts do?"
- "Search Pinterest for camping gear and give me the 10 posts with the most engagement."

## Questions

### How much does the Pinterest API cost?

From $0.004 a call; each endpoint has its own price, listed above. Failures, timeouts and missing objects are free. New accounts get trial credit, no card needed.

### Do I need a Pinterest account?

No. Only public data is read; no platform account, cookie or authorisation is needed.

### Where do I find the IDs?

A pin is the number after /pin/, or the link itself; a board takes its link (pinterest.com/user/board/).

### How fresh is the data?

Each call reads the platform at that moment; `meta.fetched_at` says when.

### How do I let Claude or Cursor read Pinterest?

Install the [FeedMCP MCP server](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) in your AI and just ask; it picks the endpoint and calls it.

### Can this get my account banned?

No. Calls do not go through your account.

## Related guides, comparisons & answers

- [Is there a unified API for Pinterest pins/boards and Threads public posts?](https://feedmcp.com/answers/pinterest-and-threads-data-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)

---

HTML version: https://feedmcp.com/apis/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis

---

> Live page: [https://feedmcp.com/apis/pinterest/](https://feedmcp.com/apis/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-apis)
