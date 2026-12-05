---
title: "Status | FeedMCP"
description: "Whether each platform is working, from the last 30 minutes of calls."
canonical: "https://feedmcp.com/status/"
---
# Status

Computed from the last 30 minutes of real calls, every 10 minutes. Only platform and service errors count, not bad requests.

<div id="platform-status" class="grid" data-api="https://api.feedmcp.com" aria-live="polite"><p class="muted">Loading…</p></div>

| State | Meaning |
| --- | --- |
| Normal | Under 10% errors |
| Degraded | 10–50% errors; retries help |
| Down | Over 50% errors |
| Unknown | No recent calls |

Machine-readable: `GET https://api.feedmcp.com/v1/catalog/status` (free, no key).

---

HTML version: https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site

---

> Live page: [https://feedmcp.com/status/](https://feedmcp.com/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-site)
