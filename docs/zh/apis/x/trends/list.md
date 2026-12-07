---
title: "X 热门趋势 API：每次 $0.009 | FeedMCP"
description: "一个国家（或全球）此刻的 X 热门趋势，按排名返回最多 10 条。 成功取到榜单一次 $0.009。榜单是空的（平台这次没答上来）、平台出错、超时都不收费，可以直接重试。"
canonical: "https://feedmcp.com/zh/apis/x/trends/list/"
---
[数据接口](../../../apis.md) / [X（Twitter）](../../x.md)


# X 热门趋势 API

一个国家（或全球）此刻的 X 热门趋势，按排名返回最多 10 条。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/x/trends/list` |
| ID | `x.trends.list` |
| 价格 | **$0.009** / 次 |
| 返回 | 一页 热榜条目对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 没有热度值；`label` 是平台给的分类，例如「Sports · Trending」。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `country` | `Worldwide` / `UnitedStates` / `UnitedKingdom` / `Canada` / `Australia` / `India` / `Japan` / `SouthKorea` / `Indonesia` / `Philippines` / `Singapore` / `Malaysia` / `Thailand` / `Brazil` / `Mexico` / `Argentina` / `Germany` / `France` / `Spain` / `Italy` / `Netherlands` / `Turkey` / `SaudiArabia` / `Nigeria` | 否 | 国家英文名，不带空格，例如 UnitedStates、UnitedKingdom、Japan、India、Brazil、Germany；Worldwide 是全球，默认 `UnitedStates` |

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

成功取到榜单一次 $0.009。榜单是空的（平台这次没答上来）、平台出错、超时都不收费，可以直接重试。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=x.trends.list&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/x/trends/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/x/trends/list",
    params={},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/x/trends/list", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "x.trends.list",
  "params": {},
  "max_price": "0.009"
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
        "rank": 1,
        "platform": "x",
        "keyword": "#FirstSnow",
        "heat": null,
        "label": null,
        "url": "https://x.com/search?q=%23FirstSnow"
      },
      {
        "rank": 2,
        "platform": "x",
        "keyword": "Yosemite",
        "heat": null,
        "label": null,
        "url": "https://x.com/search?q=Yosemite"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "x.trends.list",
    "platform": "x",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0afc70419fa17b4",
    "billing": {
      "charged": true,
      "amount": "0.009",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## X（Twitter）的其他接口

- [X 帖子搜索](https://feedmcp.com/zh/apis/x/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.002
- [X 帖子详情](https://feedmcp.com/zh/apis/x/posts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.002
- [X 帖子的回复](https://feedmcp.com/zh/apis/x/posts/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.002
- [X 账号资料](https://feedmcp.com/zh/apis/x/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.002
- [X 账号的帖子](https://feedmcp.com/zh/apis/x/users/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.002
- [X 账号的粉丝](https://feedmcp.com/zh/apis/x/users/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.002
- [X 账号的关注](https://feedmcp.com/zh/apis/x/users/following/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.002
- [X 帖子的转发者](https://feedmcp.com/zh/apis/x/posts/retweeters/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.002
- [X 社区资料](https://feedmcp.com/zh/apis/x/communities/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.002
- [X 社区成员](https://feedmcp.com/zh/apis/x/communities/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.002
- [X 社区的帖子](https://feedmcp.com/zh/apis/x/communities/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.002
- [X 列表的帖子](https://feedmcp.com/zh/apis/x/lists/posts/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.002
- [X 列表的成员](https://feedmcp.com/zh/apis/x/lists/members/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.002
- [X 列表的关注者](https://feedmcp.com/zh/apis/x/lists/followers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.002
- [X 帖子的引用](https://feedmcp.com/zh/apis/x/posts/quotes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0003 per item ($0.0003–0.006 a call)
- [X 账号被提及](https://feedmcp.com/zh/apis/x/users/mentions/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0003 per item ($0.0003–0.006 a call)
- [X 对话串](https://feedmcp.com/zh/apis/x/posts/thread/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0003 per item ($0.0003–0.015 a call)
- [X 长文](https://feedmcp.com/zh/apis/x/posts/article/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.002
- [X 账号搜索](https://feedmcp.com/zh/apis/x/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0004 per item ($0.0004–0.008 a call)
- [X 视频字幕](https://feedmcp.com/zh/apis/x/posts/transcript/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006

## 常见问题

### X 热门趋势接口多少钱？

成功取到榜单一次 $0.009。榜单是空的（平台这次没答上来）、平台出错、超时都不收费，可以直接重试。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

帖子 ID 是链接 /status/ 后面的数字；账号用用户名（@ 后面那一串，不带 @）。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `x.trends.list`。

## 相关问题解答与指南

- [指南：多平台视频字幕提取指南：把 TikTok、YouTube、Instagram、X 视频喂给大模型](https://feedmcp.com/zh/guides/tiktok-youtube-transcripts-ai/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：X（Twitter）按条计费省钱指南：如何以 $0.0003/条 搭建低成本监控流](https://feedmcp.com/zh/guides/x-twitter-pay-per-item-guide/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用 AI 或 API 批量提取短视频和长视频（TikTok、YouTube、Instagram、X、广告视频）的字幕与逐字稿？](https://feedmcp.com/zh/answers/extract-video-transcripts-subtitles-api-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/x/trends/list/](https://feedmcp.com/zh/apis/x/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
