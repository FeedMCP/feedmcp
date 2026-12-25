---
title: "微信账号搜索 API：每次 $0.03 起 | FeedMCP"
description: "通过微信搜一搜按关键词找公众号、服务号、视频号和小程序：原始 ID、微信号、名字、简介、头像、认证主体和账号类型，可只看其中一类。 $0.03（自动选择备用线路时 $0.05）。未限价时会在余额和 Key 上限内自动选择线路，试用账户可能优先使用高价稳定线路。只接受基础价时将 X-Max-Price 或 max_price 设为 0.03。失败免费。搜索成功但结果为空也收费。"
canonical: "https://feedmcp.com/zh/apis/wechat/accounts/search/"
---
[数据接口](../../../apis.md) / [微信搜一搜](../../wechat.md)


# 微信账号搜索 API

通过微信搜一搜按关键词找公众号、服务号、视频号和小程序：原始 ID、微信号、名字、简介、头像、认证主体和账号类型，可只看其中一类。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/wechat/accounts/search` |
| ID | `wechat.accounts.search` |
| 价格 | **$0.03（自动选择备用线路时 $0.05）** |
| 返回 | 一页 账号对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 一页里公众号、服务号、视频号和小程序混在一起，`category` 是账号类型。用 `type` 只看一类时，按原页过滤，某一页可能一个都不剩，但 `page.next_cursor` 照常给。公众号的 `handle` 是微信号，可以传给[公众号主体](https://feedmcp.com/zh/apis/wechat_mp/accounts/owner/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `keyword` | string | 是 | 搜索关键词 |
| `type` | `all` / `official` / `channels` / `miniprogram` | 否 | all 全部、official 公众号和服务号、channels 视频号、miniprogram 小程序，默认 `all` |
| `cursor` | string | 否 | 翻页游标。第一页不传；下一页传上一页返回的 page.next_cursor。每一页单独计费 |

## 返回字段

`data.items` 是一组「账号」对象，所有平台字段相同：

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

$0.03（自动选择备用线路时 $0.05）。未限价时会在余额和 Key 上限内自动选择线路，试用账户可能优先使用高价稳定线路。只接受基础价时将 X-Max-Price 或 max_price 设为 0.03。失败免费。搜索成功但结果为空也收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=wechat.accounts.search&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/wechat/accounts/search?keyword=%E9%9C%B2%E8%90%A5" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/wechat/accounts/search",
    params={"keyword": "露营"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/wechat/accounts/search?keyword=%E9%9C%B2%E8%90%A5", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "wechat.accounts.search",
  "params": {
    "keyword": "露营"
  },
  "max_price": "0.05"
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
        "id": "gh_dc6185c12b59",
        "platform": "wechat",
        "name": "轻露营",
        "handle": "LITE-LIFESTYLE",
        "bio": "露营生活方式",
        "avatar": "https://mmbiz.qpic.cn/a.png",
        "url": null,
        "verified": true,
        "verified_reason": "山野文化有限公司",
        "category": "公众号",
        "metrics": {}
      },
      {
        "id": "v2_060000231003b20mock@finder",
        "platform": "wechat",
        "name": "露营季",
        "handle": null,
        "bio": "探访营地",
        "avatar": "https://wx.qlogo.cn/finderhead/a",
        "url": null,
        "verified": true,
        "verified_reason": "户外博主",
        "category": "视频号",
        "metrics": {}
      }
    ]
  },
  "page": {
    "next_cursor": "eyJjdXJzb3IiOjIwfQ",
    "has_more": true
  },
  "warnings": [],
  "meta": {
    "endpoint": "wechat.accounts.search",
    "platform": "wechat",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "78a30834bab340f8",
    "billing": {
      "charged": true,
      "amount": "0.03",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## 微信搜一搜的其他接口

- [微信指数](https://feedmcp.com/zh/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.22
- [微信搜一搜联想词](https://feedmcp.com/zh/apis/wechat/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.22

## 常见问题

### 微信账号搜索接口多少钱？

$0.03（自动选择备用线路时 $0.05）。未限价时会在余额和 Key 上限内自动选择线路，试用账户可能优先使用高价稳定线路。只接受基础价时将 X-Max-Price 或 max_price 设为 0.03。失败免费。搜索成功但结果为空也收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

传关键词即可。搜到的公众号用 gh_ 开头的原始 ID，视频号用 v2_…@finder，小程序用 gh_ 开头的原始 ID。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `wechat.accounts.search`。

## 相关问题解答与指南

- [指南：微信视频号有 API 吗？用 Python 定期跟踪账号作品、评论与直播回放（2026）](https://feedmcp.com/zh/guides/wechat-channels-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：用 Python 自动采集微信公众号历史文章、阅读点赞数与留言](https://feedmcp.com/zh/guides/wechat-mp-articles-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么让 ChatGPT、Claude 等 AI 读取微信公众号文章全文、阅读点赞数和评论？](https://feedmcp.com/zh/answers/can-ai-read-wechat-official-accounts/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么批量导出某个微信公众号的历史文章列表和正文？](https://feedmcp.com/zh/answers/export-wechat-mp-article-history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [wewe-rss / we-mp-rss 经常失效或小号被封，有什么稳定的公众号数据替代方案？](https://feedmcp.com/zh/answers/wewe-rss-alternative/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/wechat/accounts/search/](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
