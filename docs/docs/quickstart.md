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

Get the Douyin trending list (cURL):

```bash
curl "https://api.feedmcp.com/v1/douyin/trends/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

Or call it with the zero-dependency Python SDK (`pip install feedmcp-sdk`, [PyPI](https://pypi.org/project/feedmcp-sdk/)):

```python
from feedmcp import FeedMCPClient

client = FeedMCPClient()  # 读取环境变量 FEEDMCP_API_KEY
res = client.call("douyin.trends.list", max_price="0.002")
print(res["data"]["items"][:5])
```

`data.items` holds the list; `meta.billing` says what the call cost and what is left. You can also browse and test all 193 endpoints interactively in the [Apifox Chinese docs](https://feedmcp.apifox.cn).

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
