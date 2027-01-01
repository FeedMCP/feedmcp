---
title: "抖音账号换星图 ID API：每次 $0.003 | FeedMCP"
description: "用抖音账号的 sec_user_id（或主页链接）查它在星图上的达人 ID，星图类接口都要这个 ID。 成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/"
---
[数据接口](../../../../apis.md) / [抖音](../../../douyin.md)


# 抖音账号换星图 ID API

用抖音账号的 sec_user_id（或主页链接）查它在星图上的达人 ID，星图类接口都要这个 ID。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/douyin/xingtu/creators/lookup` |
| ID | `douyin.xingtu.creators.lookup` |
| 价格 | **$0.003** / 次 |
| 返回 | 一个 达人对象 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 星图达人 ID 和抖音的 sec_user_id 不是一个东西。没入驻星图的账号返回「对象不存在」，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 是 | 抖音账号的 sec_user_id，或者抖音主页链接 |

## 返回字段

`data.item` 是一个「达人」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 营销平台上的达人 ID：抖音是星图 ID，小红书是用户 ID；同一平台的达人类接口都用它 |
| `platform` | string | 内容平台：douyin、xiaohongshu |
| `name` | string \| null | 昵称 |
| `avatar` | string \| null | 头像 |
| `gender` | 'male' \| 'female' \| null | 性别 |
| `location` | string \| null | 地区 |
| `account_id` | string \| null | 对应的内容平台账号 ID（抖音 sec_user_id、小红书用户 ID），可以传给账号接口 |
| `handle` | string \| null | 抖音号、小红书号 |
| `url` | string \| null | 星图或蒲公英上的达人主页 |
| `mcn` | string \| null | 签约机构（只有蒲公英博主资料） |
| `uid` | string \| null | 抖音数字 uid（只有星图；巨量算数的达人接口要用） |
| `tags` | string[] | 内容标签 |
| `followers` | number \| null | 粉丝数 |
| `prices` | {type, price}[] | 报价（人民币）：星图是 21–60 秒和 60 秒以上视频（只有搜索结果带，完整报价用报价接口），蒲公英是图文和视频笔记 |
| `metrics.expected_views` | number \| null | 星图预估的单条播放量 |
| `metrics.views_median_30d` | number \| null | 近 30 天播放中位数 |
| `metrics.interaction_rate_30d` | number \| null | 近 30 天互动率，0–1 |
| `metrics.completion_rate_30d` | number \| null | 近 30 天完播率，0–1 |
| `metrics.cpm_21_60s` | number \| null | 21–60 秒视频的预估 CPM（元） |
| `metrics.star_index` | number \| null | 星图指数 |
| `metrics.read_median` | number \| null | 蒲公英：阅读中位数 |
| `metrics.engagement_median` | number \| null | 蒲公英：互动中位数 |
| `metrics.picture_read_cost` | number \| null | 蒲公英：图文单次阅读成本（元） |

## 什么时候扣费

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=douyin.xingtu.creators.lookup&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/douyin/xingtu/creators/lookup?id=MS4wLjABAAAAT2fGXAGTL9txwjo9cQYd8sraQxCp3GHXgd1vJcl71X_avUlCqtRe1hciRrmuRYH3" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/douyin/xingtu/creators/lookup",
    params={"id": "MS4wLjABAAAAT2fGXAGTL9txwjo9cQYd8sraQxCp3GHXgd1vJcl71X_avUlCqtRe1hciRrmuRYH3"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=30,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/douyin/xingtu/creators/lookup?id=MS4wLjABAAAAT2fGXAGTL9txwjo9cQYd8sraQxCp3GHXgd1vJcl71X_avUlCqtRe1hciRrmuRYH3", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "douyin.xingtu.creators.lookup",
  "params": {
    "id": "MS4wLjABAAAAT2fGXAGTL9txwjo9cQYd8sraQxCp3GHXgd1vJcl71X_avUlCqtRe1hciRrmuRYH3"
  },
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
    "item": {
      "id": "7439277672863105076",
      "platform": "douyin",
      "name": "山野纪录",
      "avatar": "https://p11.douyinpic.com/a.jpeg",
      "gender": null,
      "location": null,
      "account_id": "MS4wLjABAAAAT2fGXAGTL9txwjo9cQYd8sraQxCp3GHXgd1vJcl71X_avUlCqtRe1hciRrmuRYH3",
      "handle": null,
      "url": "https://www.xingtu.cn/ad/creator/author-homepage/douyin-video/7439277672863105076",
      "uid": "4317100619601754",
      "tags": [],
      "followers": null,
      "prices": [],
      "metrics": {
        "completion_rate": 0.54
      }
    }
  },
  "page": null,
  "warnings": [],
  "meta": {
    "endpoint": "douyin.xingtu.creators.lookup",
    "platform": "douyin",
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

## 抖音的其他接口

- [抖音作品详情](https://feedmcp.com/zh/apis/douyin/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [抖音作品评论](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [抖音账号资料](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [抖音账号的作品](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [抖音热榜](https://feedmcp.com/zh/apis/douyin/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [抖音视频搜索](https://feedmcp.com/zh/apis/douyin/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.03
- [抖音评论的回复](https://feedmcp.com/zh/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [抖音账号搜索](https://feedmcp.com/zh/apis/douyin/users/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [星图达人搜索](https://feedmcp.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [星图达人资料](https://feedmcp.com/zh/apis/douyin/xingtu/creators/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006（自动选择备用线路时 $0.07）
- [星图达人报价](https://feedmcp.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.06
- [星图达人粉丝画像](https://feedmcp.com/zh/apis/douyin/xingtu/creators/followers/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [星图达人观众画像](https://feedmcp.com/zh/apis/douyin/xingtu/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [星图达人传播数据](https://feedmcp.com/zh/apis/douyin/xingtu/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006（自动选择备用线路时 $0.15）
- [星图达人性价比](https://feedmcp.com/zh/apis/douyin/xingtu/creators/costs/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.01
- [星图达人内容分布](https://feedmcp.com/zh/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [星图达人的作品](https://feedmcp.com/zh/apis/douyin/xingtu/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [星图相似达人](https://feedmcp.com/zh/apis/douyin/xingtu/creators/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [星图视频数据报告](https://feedmcp.com/zh/apis/douyin/xingtu/videos/report/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [巨量算数关键词指数](https://feedmcp.com/zh/apis/douyin/index/keywords/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.01
- [巨量算数关联词](https://feedmcp.com/zh/apis/douyin/index/keywords/related/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [巨量算数关键词人群画像](https://feedmcp.com/zh/apis/douyin/index/keywords/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [巨量算数实时热点](https://feedmcp.com/zh/apis/douyin/index/trends/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [巨量算数高指数视频](https://feedmcp.com/zh/apis/douyin/index/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [巨量算数达人核心指标](https://feedmcp.com/zh/apis/douyin/index/creators/metrics/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [巨量算数达人粉丝画像](https://feedmcp.com/zh/apis/douyin/index/creators/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [巨量算数达人热门视频](https://feedmcp.com/zh/apis/douyin/index/creators/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [抖音账号每日数据](https://feedmcp.com/zh/apis/douyin/users/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003
- [抖音商品详情](https://feedmcp.com/zh/apis/douyin/shop/products/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.025
- [抖音商品搜索](https://feedmcp.com/zh/apis/douyin/shop/products/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.0124

## 常见问题

### 抖音账号换星图 ID接口多少钱？

成功取到数据一次 $0.003。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

作品 ID 是视频链接 /video/ 后面的数字；账号用主页链接 /user/ 后面的 sec_user_id，不是抖音号。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `douyin.xingtu.creators.lookup`。

## 相关问题解答与指南

- [指南：抖音有 API 吗？用 Python 关键词搜视频、抓评论与查播放点赞（2026）](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [指南：用 AI + MCP 做跨平台评论区痛点挖掘（TikTok + Reddit + 小红书 + 抖音）](https://feedmcp.com/zh/guides/social-comment-pain-point-mining/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [FeedMCP、DataXAPI、Qovia 和 AIsa 有什么区别？社媒数据 MCP 应该选哪家？](https://feedmcp.com/zh/answers/feedmcp-vs-dataxapi-vs-qovia-vs-aisa/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么用远程 MCP 统一调用抖音、小红书和 X API？](https://feedmcp.com/zh/answers/raw-social-apis-with-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
- [怎么在 OpenClaw（龙虾）、Antigravity、Windsurf 或 Grok 中接入小红书和抖音数据 MCP？](https://feedmcp.com/zh/answers/connect-openclaw-antigravity-grok-to-social-media-mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)

---

网页版: https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/](https://feedmcp.com/zh/apis/douyin/xingtu/creators/lookup/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
