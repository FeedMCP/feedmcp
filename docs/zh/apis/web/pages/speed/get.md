---
title: "网页测速 API：每次 $0.0155 | FeedMCP"
description: "用 Google Lighthouse 现场测一个网页：性能、无障碍、最佳做法和 SEO 四项得分，LCP、CLS、TBT 等加载用时，网页多大，以及没通过的检查项。可选手机或电脑，一般一分钟多。 测完拿到结果一次 $0.0155，同一个结果用 `task_id` 再取不重复收费。还在测、打不开网页、参数错误、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/web/pages/speed/get/"
---
[数据接口](../../../../apis.md) / [网页检测](../../../web.md)


# 网页测速 API

用 Google Lighthouse 现场测一个网页：性能、无障碍、最佳做法和 SEO 四项得分，LCP、CLS、TBT 等加载用时，网页多大，以及没通过的检查项。可选手机或电脑，一般一分钟多。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/web/pages/speed/get` |
| ID | `web.pages.speed.get` |
| 价格 | **$0.0155** / 次 |
| 返回 | 一个 网页测速对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 现场打开网页测一遍，一般一分钟多，超时时间设 60 秒。45 秒内没测完，会先返回 `status: "processing"` 和 `task_id`，这时不收费；过 20 秒只传 `task_id` 再调一次，还没好就隔一会儿再取。每次的结果会有些波动，多测几次取中间值更准。测试从海外打开网页，国内网站测出来会偏慢。`issues` 里的说明是英文。打不开的网页不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `url` | string | <span class="nw">二选一</span> | 网页的完整网址。要是公开的网页，不支持 IP、带端口的地址和要登录的网页 |
| `device` | `mobile` / `desktop` | 否 | 按手机（mobile）还是电脑（desktop）测，默认 `mobile` |
| `task_id` | string | <span class="nw">二选一</span> | 上次返回「处理中」时给的 task_id：用它取结果，不会重新测。24 小时内有效，同一次测速只收一次钱 |

## 返回字段

`data.item` 是一个「网页测速」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `status` | string | completed 已测完；processing 还在测，这次没扣费，过一会儿只传 task_id 再调一次 |
| `task_id` | string | 取这次结果用的编号，24 小时内有效。已经收过费的结果再取不收费 |
| `retry_after_seconds` | number | 只有 processing 时有：建议隔多少秒再来取 |
| `id` | string | 最后打开的网址 |
| `platform` | string | 固定是 web |
| `url / final_url` | string | 你传的网址和跳转后的网址 |
| `device` | string | mobile 手机、desktop 电脑 |
| `tested_at` | string \| null | 什么时候测的，ISO 8601，UTC |
| `scores` | object | 四项得分，0–100：performance 性能、accessibility 无障碍、best_practices 最佳做法、seo |
| `lab` | object | 测出来的用时，毫秒：fcp_ms 出现第一块内容、lcp_ms 出现最大一块内容、tbt_ms 卡住多久、speed_index_ms 整体出现速度、interactive_ms 能流畅操作、server_response_ms 服务器响应；cls 是画面跳动的程度，越小越好 |
| `page_bytes` | number \| null | 整个网页一共下载多少字节 |
| `issues` | object[] | 没通过的检查项，速度的在前：id、category（performance、accessibility、best_practices、seo）、title、detail、score（0–100） |

## 什么时候扣费

测完拿到结果一次 $0.0155，同一个结果用 `task_id` 再取不重复收费。还在测、打不开网页、参数错误、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=web.pages.speed.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/web/pages/speed/get?url=https%3A%2F%2Fwww.example.com%2F" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/web/pages/speed/get",
    params={"url": "https://www.example.com/"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/web/pages/speed/get?url=https%3A%2F%2Fwww.example.com%2F", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "web.pages.speed.get",
  "params": {
    "url": "https://www.example.com/"
  },
  "max_price": "0.0155"
}
```

## 返回示例

示例数据是虚构的，格式和真实返回一致。

```json
{
  "code": "ok",
  "request_id": "req_7Qm2kXb9TzLp",
  "data": {
    "item": {
      "platform": "web",
      "status": "completed",
      "task_id": "",
      "id": "https://www.example.com/",
      "url": "https://www.example.com/",
      "final_url": "https://www.example.com/",
      "device": "mobile",
      "tested_at": "2025-11-18T21:06:40.000Z",
      "scores": {
        "performance": 72,
        "accessibility": 95,
        "best_practices": 96,
        "seo": 100
      },
      "lab": {
        "fcp_ms": 1800,
        "lcp_ms": 3100,
        "tbt_ms": 220,
        "cls": 0.02,
        "speed_index_ms": 3600,
        "interactive_ms": 4200,
        "server_response_ms": 90
      },
      "page_bytes": 1850000,
      "issues": [
        {
          "id": "unused-javascript",
          "category": "performance",
          "title": "Reduce unused JavaScript",
          "detail": "Est savings of 180 KiB",
          "score": 50
        },
        {
          "id": "color-contrast",
          "category": "accessibility",
          "title": "Background and foreground colors do not have a sufficient contrast ratio.",
          "detail": null,
          "score": 0
        }
      ]
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "web.pages.speed.get",
    "platform": "web",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.0155",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## 网页检测的其他接口

- [网页 SEO 体检](https://feedmcp.com/zh/apis/web/pages/audit/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003

## 常见问题

### 网页测速接口多少钱？

测完拿到结果一次 $0.0155，同一个结果用 `task_id` 再取不重复收费。还在测、打不开网页、参数错误、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

传网页的完整网址，例如 https://www.example.com/blog。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `web.pages.speed.get`。

---

网页版: https://feedmcp.com/zh/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/web/pages/speed/get/](https://feedmcp.com/zh/apis/web/pages/speed/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
