---
title: "请求和返回 | FeedMCP 文档"
description: "统一的返回格式、翻页方法和 view=full。"
canonical: "https://feedmcp.com/zh/docs/requests/"
---
[文档](../docs.md)


# 请求和返回

## 请求

接口 ID 把点换成斜杠就是路径：`douyin.videos.comments.list` 是 `GET /v1/douyin/videos/comments/list`。参数放在查询字符串里；也可以用 POST 发 JSON。

## 返回

所有接口都返回同一种格式：

```json
{
  "code": "ok",
  "request_id": "req_…",
  "data": {
    "items": [
      "…"
    ]
  },
  "page": {
    "next_cursor": "…",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "douyin.videos.comments.list",
    "platform": "douyin",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "billing": {
      "charged": true,
      "amount": "0.003",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

| 字段 | 说明 |
| --- | --- |
| `data.item` / `data.items` | 单个对象接口返回 item，列表接口返回 items |
| `page.next_cursor` | 下一页的游标；为 null 表示没有了 |
| `meta.billing` | 这次扣了多少、还剩多少（美元） |
| `meta.fetched_at` | 从平台取数的时间 |
| `warnings` | 提示，例如「No results」 |
| `request_id` | 这次调用的编号，查账和反馈问题时用 |

## 翻页

列表接口有 `page.next_cursor` 时，把它原样作为 `cursor` 参数传回来，其他参数保持不变。每一页单独计费。请使用同一接口和同一把 API Key。旧版游标失效时，从第一页重新获取。

## 要等一会儿的回答

[AI 回答接口](https://feedmcp.com/zh/apis/ai_answers/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)要等 AI 答完，有时超过 45 秒。这时先返回 `data.item.status: "processing"` 和 `task_id`，不收费；过 20 秒只传 `task_id` 再调同一个接口。`task_id` 24 小时内有效，同一个回答只收一次钱。[网页测速](https://feedmcp.com/zh/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)也是这样取结果。

## view=full

加上 `view=full`，`raw` 只包含已核对的平台业务字段。单个对象返回对象，列表返回业务对象数组；没有已核对字段的接口或数据返回 `raw: null`。统一数据和计费规则照常，翻页使用 `page.next_cursor`。

## 查一次调用

```bash
curl "https://api.feedmcp.com/v1/calls/req_…" -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

---

网页版: https://feedmcp.com/zh/docs/requests/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs

---

> 在线文档：[https://feedmcp.com/zh/docs/requests/](https://feedmcp.com/zh/docs/requests/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)
