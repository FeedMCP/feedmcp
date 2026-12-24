---
title: "公众号主体信息 API：每次 $0.22 | FeedMCP"
description: "一个公众号的注册主体：公司名、主体类型、注册国家、认证状态和日期、注册时间，以及授权的第三方服务。 成功取到数据一次 $0.22。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/"
---
[数据接口](../../../../apis.md) / [微信公众号](../../../wechat_mp.md)


# 公众号主体信息 API

一个公众号的注册主体：公司名、主体类型、注册国家、认证状态和日期、注册时间，以及授权的第三方服务。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/wechat_mp/accounts/owner/get` |
| ID | `wechat_mp.accounts.owner.get` |
| 价格 | **$0.22** / 次 |
| 返回 | 一个 账号对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 要传公众号的微信号、文章链接里的 __biz，或一篇文章链接；gh_ 开头的原始 ID 查不了。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | <span class="nw">二选一</span> | 公众号的微信号（账号搜索结果里的 handle），或文章链接里 __biz= 后面那串 |
| `url` | string | <span class="nw">二选一</span> | 这个公众号的任意一篇文章链接 |

可传 `view=full` 附上已核对的平台业务字段（`raw`），价格不变。

## 返回字段

`data.item` 是一个「账号」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 账号 ID，就是这个平台账号接口要的 id：TikTok、Instagram、X、Threads 是用户名，Telegram 是频道名，Reddit 是版块名，LinkedIn 是主页链接 /in/ 或 /company/ 后面那一串，Facebook 是主页名或数字 ID，YouTube 是 UC 开头的频道 ID，抖音是 sec_user_id，快手是数字用户 ID，视频号是 v2_…@finder，知乎是主页链接里的用户 ID，小红书是用户 ID，B 站和微博是 UID，公众号是原始 ID |
| `platform` | string | 平台 |
| `name` | string \| null | 昵称 |
| `handle` | string \| null | 平台号：用户名、抖音号、小红书号、微信号 |
| `uid` | string \| null | 抖音数字 uid（只有抖音账号；巨量算数的达人接口要用） |
| `bio` | string \| null | 简介 |
| `avatar` | string \| null | 头像地址 |
| `url` | string \| null | 主页链接 |
| `verified` | boolean \| null | 是否认证 |
| `verified_reason` | string \| null | 认证说明或认证主体 |
| `metrics.followers` | number \| null | 粉丝数 |
| `metrics.following` | number \| null | 关注数 |
| `metrics.posts` | number \| null | 作品或文章数 |
| `metrics.likes` | number \| null | 获赞数 |
| `metrics.views` | number \| null | 总播放量（只有 YouTube 频道） |
| `metrics.employees` | number \| null | 员工数（只有 LinkedIn 公司） |
| `metrics.weekly_active_users` | number \| null | 每周活跃人数（只有 Reddit 版块） |
| `metrics.articles` | number \| null | 文章数（只有知乎账号搜索） |
| `private` | boolean \| null | 是否私密账号（只有 Instagram 账号搜索） |
| `owner` | object \| null | 公众号注册主体：name 公司名、country、registered_at 注册时间、verified_at 认证日期、third_party_services 授权的第三方（只有公众号主体接口） |
| `metrics.ads` | number \| null | 大约有多少条广告（只有 Google 广告主） |
| `metrics.instagram_followers` | number \| null | 关联的 Instagram 粉丝数（只有 Meta 广告主） |
| `location` | string \| null | 地区（LinkedIn、Facebook） |
| `category` | string \| null | 类别：Facebook 主页类别、LinkedIn 公司行业、微信账号类型（公众号、服务号、视频号、小程序） |
| `website` | string \| null | 官网（LinkedIn 公司、Facebook 主页） |
| `experience` | object[] | LinkedIn 个人公开的任职组织：organization、location、start、end |
| `education` | object[] | LinkedIn 个人公开的学校和组织：school、start、end |

## 什么时候扣费

成功取到数据一次 $0.22。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=wechat_mp.accounts.owner.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/wechat_mp/accounts/owner/get?id=rmrbwx" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/wechat_mp/accounts/owner/get",
    params={"id": "rmrbwx"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/wechat_mp/accounts/owner/get?id=rmrbwx", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "wechat_mp.accounts.owner.get",
  "params": {
    "id": "rmrbwx"
  },
  "max_price": "0.22"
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
      "id": "gh_363b924965e9",
      "platform": "wechat_mp",
      "name": "山野纪录",
      "handle": "shanye",
      "bio": "记录每一次出发",
      "avatar": null,
      "url": null,
      "verified": true,
      "verified_reason": "企业认证",
      "category": "企业",
      "location": "浙江",
      "metrics": {},
      "owner": {
        "name": "山野文化有限公司",
        "country": "中国",
        "registered_at": "2019-02-21",
        "verified_at": "2025-12-10",
        "third_party_services": [
          "某编辑器"
        ]
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "wechat_mp.accounts.owner.get",
    "platform": "wechat_mp",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "703c8be9809d98ce",
    "billing": {
      "charged": true,
      "amount": "0.22",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## 微信公众号的其他接口

- [公众号文章全文](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03（自动选择备用线路时 $0.05 / $0.06 / $0.08）
- [公众号文章阅读数和互动](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03（自动选择备用线路时 $0.05）
- [公众号文章留言](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [公众号资料](https://feedmcp.com/zh/apis/wechat_mp/accounts/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [公众号历史文章](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03（自动选择备用线路时 $0.06）
- [公众号留言的回复](https://feedmcp.com/zh/apis/wechat_mp/articles/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [公众号文章搜索](https://feedmcp.com/zh/apis/wechat_mp/articles/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03（自动选择备用线路时 $0.05 / $0.11）

## 常见问题

### 公众号主体信息接口多少钱？

成功取到数据一次 $0.22。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

文章用 mp.weixin.qq.com 的文章链接；公众号用 gh_ 开头的原始 ID 或微信号。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `wechat_mp.accounts.owner.get`。

## 相关问题解答与指南

- [指南：用 Python 自动采集微信公众号历史文章、阅读点赞数与留言](https://feedmcp.com/zh/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：消费品牌声量周报怎么用 API 自动生成？小红书、微博、公众号讨论量 + 微信指数（2026）](https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么让 ChatGPT、Claude 等 AI 读取微信公众号文章全文、阅读点赞数和评论？](https://feedmcp.com/zh/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/](https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
