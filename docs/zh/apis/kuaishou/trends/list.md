---
title: "快手热榜 API：每次 $0.003 | FeedMCP"
description: "快手此刻的热榜词和热度。 成功取到榜单一次 $0.003。榜单是空的（平台这次没答上来）、平台出错、超时都不收费，可以直接重试。"
canonical: "https://feedmcp.com/zh/apis/kuaishou/trends/list/"
---
[数据接口](../../../apis.md) / [快手](../../kuaishou.md)


# 快手热榜 API

快手此刻的热榜词和热度。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/kuaishou/trends/list` |
| ID | `kuaishou.trends.list` |
| 价格 | **$0.003** / 次 |
| 返回 | 一页 热榜条目对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

## 参数

没有参数。

## 返回字段

`data.items` 是一组「热榜条目」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `rank` | number | 排名；0 表示置顶 |
| `platform` | string | 平台 |
| `keyword` | string | 热搜词 |
| `heat` | number \| null | 热度值（各平台口径不同） |
| `label` | string \| null | 标签，例如「置顶」「热」 |
| `url` | string \| null | 在平台上搜索这个词的链接 |

## 什么时候扣费

成功取到榜单一次 $0.003。榜单是空的（平台这次没答上来）、平台出错、超时都不收费，可以直接重试。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=kuaishou.trends.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/kuaishou/trends/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/kuaishou/trends/list",
    params={},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/kuaishou/trends/list", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "kuaishou.trends.list",
  "params": {},
  "max_price": "0.003"
}
```

## 返回示例

示例数据是虚构的，格式和真实返回一致。

```json
{
  "code": "ok",
  "request_id": "req_7Qm2kXb9TzLp",
  "data": {
    "items": [
      {
        "rank": 0,
        "platform": "kuaishou",
        "keyword": "露营季开启",
        "heat": null,
        "label": "置顶",
        "url": "https://www.kuaishou.com/search/video?searchKey=%E9%9C%B2%E8%90%A5%E5%AD%A3%E5%BC%80%E5%90%AF"
      },
      {
        "rank": 1,
        "platform": "kuaishou",
        "keyword": "初雪",
        "heat": 13122722,
        "label": null,
        "url": "https://www.kuaishou.com/search/video?searchKey=%E5%88%9D%E9%9B%AA"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "kuaishou.trends.list",
    "platform": "kuaishou",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.003",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## 快手的其他接口

- [快手作品搜索](https://feedmcp.com/zh/apis/kuaishou/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [快手作品详情](https://feedmcp.com/zh/apis/kuaishou/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [快手作品评论](https://feedmcp.com/zh/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [快手账号资料](https://feedmcp.com/zh/apis/kuaishou/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [快手账号的作品](https://feedmcp.com/zh/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [快手带货榜](https://feedmcp.com/zh/apis/kuaishou/shop/bestsellers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [快手评论的回复](https://feedmcp.com/zh/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [快手账号搜索](https://feedmcp.com/zh/apis/kuaishou/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03

## 常见问题

### 快手热榜接口多少钱？

成功取到榜单一次 $0.003。榜单是空的（平台这次没答上来）、平台出错、超时都不收费，可以直接重试。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

作品 ID 是分享链接里 photoId= 后面那串（3x 开头）；账号用数字用户 ID（作品作者里的 id）。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `kuaishou.trends.list`。

## 相关问题解答与指南

- [指南：每天自动监控竞品账号：抖音、小红书、公众号、视频号有更新就推送到群](https://feedmcp.com/zh/guides/competitor-account-monitor/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [MediaCrawler 频繁失效、要扫码登录怎么办？有什么稳定替代方案？](https://feedmcp.com/zh/answers/mediacrawler-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/kuaishou/trends/list/](https://feedmcp.com/zh/apis/kuaishou/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
