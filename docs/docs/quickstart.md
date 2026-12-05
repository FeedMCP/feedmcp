---
title: "Quickstart | FeedMCP docs"
description: "Three steps to your first data: get a key, call, connect your AI."
canonical: "https://feedmcp.com/docs/quickstart/"
---
[Docs](../docs.md)


# Quickstart

## 1. Get a key

Sign up in the [console](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs) with your email ($0.10 trial credit) and create an API key. It is shown once; save it to an environment variable:

```bash
export FEEDMCP_API_KEY="fmk_live_…"
```

## 2. First call

Get the Douyin trending list:

```bash
curl "https://api.feedmcp.com/v1/douyin/trends/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

`data.items` holds the list; `meta.billing` says what the call cost and what is left.

## 3. Connect your AI

Install the MCP server and ask in plain words: see [MCP](https://feedmcp.com/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs).

```bash
claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"
```

## Next

- Find endpoints: [all endpoints](https://feedmcp.com/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs), or `GET https://api.feedmcp.com/v1/catalog/search?q=douyin comments` (free)
- Billing: [Billing](https://feedmcp.com/docs/billing/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)
- Errors: [Errors](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)

---

HTML version: https://feedmcp.com/docs/quickstart/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs
