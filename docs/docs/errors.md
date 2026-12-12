---
title: "Errors | FeedMCP docs"
description: "Every error code: meaning, charged or not, retry or not."
canonical: "https://feedmcp.com/docs/errors/"
---
[Docs](../docs.md)


# Errors

Errors look like this:

```json
{
  "code": "insufficient_balance",
  "message": "This call costs 0.02 USD",
  "message_zh": "余额不足",
  "request_id": "req_…",
  "charged": false,
  "retry": "no",
  "retry_after_seconds": null,
  "docs": "https://feedmcp.com/docs/errors/#insufficient_balance",
  "top_up_url": "https://feedmcp.com/console/top-up/"
}
```

`retry` values: `no`, `yes`, `once` (retry once later), `after_fix` (fix the request first), `same_key` (retry with the same Idempotency-Key).

| code | HTTP | Meaning | retry | Charged |
| --- | --- | --- | --- | --- |
| <a id="invalid_params"></a>`invalid_params` | 400 | The parameters are not valid | `after_fix` | No |
| <a id="price_above_max"></a>`price_above_max` | 400 | The price of this call is above the price limit you set (the X-Max-Price header, or max_price in MCP) | `after_fix` | No |
| <a id="unauthorized"></a>`unauthorized` | 401 | Missing or invalid API key or access token | `after_fix` | No |
| <a id="insufficient_balance"></a>`insufficient_balance` | 402 | Insufficient balance | `no` | No |
| <a id="key_spend_cap_reached"></a>`key_spend_cap_reached` | 402 | This key has reached the spend cap you set on it. The cap belongs to this key, not to your account balance, and topping up does not raise it: raise or remove the key's cap in the console | `no` | No |
| <a id="forbidden"></a>`forbidden` | 403 | Not allowed | `no` | No |
| <a id="not_found"></a>`not_found` | 404 | The object does not exist, was deleted or is not visible | `no` | No |
| <a id="video_too_long"></a>`video_too_long` | 422 | The video is longer than two minutes; on this platform only videos up to two minutes can be transcribed | `no` | No |
| <a id="unknown_endpoint"></a>`unknown_endpoint` | 404 | There is no such endpoint | `no` | No |
| <a id="idempotency_conflict"></a>`idempotency_conflict` | 409 | This Idempotency-Key was used for a different request | `after_fix` | No |
| <a id="rate_limited"></a>`rate_limited` | 429 | Too many calls | `yes` | No |
| <a id="upstream_error"></a>`upstream_error` | 502 | The platform could not be read just now | `once` | No |
| <a id="free_quota_paused"></a>`free_quota_paused` | 503 | The free trial call budget is currently full and resets at midnight Beijing time. Accounts that have topped up are not affected. | `yes` | No |
| <a id="upstream_timeout"></a>`upstream_timeout` | 504 | The platform took too long to answer | `same_key` | No |
| <a id="internal_error"></a>`internal_error` | 500 | Internal error | `same_key` | No |

---

HTML version: https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs

---

> Live page: [https://feedmcp.com/docs/errors/](https://feedmcp.com/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs) · [Get a free $0.10 API key (no card)](https://feedmcp.com/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=en-docs)
