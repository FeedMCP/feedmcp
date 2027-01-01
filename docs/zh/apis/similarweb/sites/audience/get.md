---
title: "Similarweb 网站受众 API：每次 $0.006 | FeedMCP"
description: "一个网站的访问者是谁：男女比例、年龄分布、还常看哪些类目、话题和网站，以及自然搜索和付费搜索各占多少。 成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。"
canonical: "https://feedmcp.com/zh/apis/similarweb/sites/audience/get/"
---
[数据接口](../../../../apis.md) / [Similarweb](../../../similarweb.md)


# Similarweb 网站受众 API

一个网站的访问者是谁：男女比例、年龄分布、还常看哪些类目、话题和网站，以及自然搜索和付费搜索各占多少。

| 项目 | 值 |
| --- | --- |
| 地址 | `GET https://api.feedmcp.com/v1/similarweb/sites/audience/get` |
| ID | `similarweb.sites.audience.get` |
| 价格 | **$0.006** / 次 |
| 返回 | 一页 分布对象列表 |
| 认证 | `Authorization: Bearer $FEEDMCP_API_KEY` |

> 一般 10–20 秒，没有数据时要等 30 多秒，超时时间建议设 60 秒。`gender`、`age`、`search_traffic` 有占比；`interest`、`topic`、`site` 只有名单，按从多到少排。访问量小的网站没有数据，返回 404，不收费。

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `domain` | string | 是 | 网站域名，例如 nike.com；也可以传这个网站的链接。子域名单独统计，开头的 www. 会去掉 |

## 返回字段

`data.items` 是一组「分布」对象，所有平台字段相同：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `platform` | string | 平台 |
| `dimension` | string | 维度：网站受众是 gender、age、search_traffic、interest、topic、site，Google 分地区热度是 region |
| `title` | string \| null | 平台上的名称，例如年龄分布 |
| `summary` | string \| null | 平台给的一句话结论，例如「31到40岁居多,占比42%」 |
| `items` | {label, value, share, tgi}[] | 每一项的人数（或条数）、占比（0–1）和 TGI（偏好度，100 是平均，大于 100 表示更偏好；只有巨量算数给），从多到少 |

## 什么时候扣费

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

每次返回的 `meta.billing` 里写着这次扣了多少、还剩多少余额。

## 调用示例

想先看看真实返回？登录后在控制台的 [Playground](https://feedmcp.com/zh/console/playground/?endpoint=similarweb.sites.audience.get&utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 填参数直接运行，价格一样，失败不收费。

### cURL

```bash
curl "https://api.feedmcp.com/v1/similarweb/sites/audience/get?domain=nike.com" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

### Python

```python
import os, requests

r = requests.get(
    "https://api.feedmcp.com/v1/similarweb/sites/audience/get",
    params={"domain": "nike.com"},
    headers={"Authorization": f"Bearer {os.environ['FEEDMCP_API_KEY']}"},
    timeout=60,
)
print(r.json())
```

### JavaScript

```js
const res = await fetch("https://api.feedmcp.com/v1/similarweb/sites/audience/get?domain=nike.com", {
  headers: { Authorization: `Bearer ${process.env.FEEDMCP_API_KEY}` },
});
console.log(await res.json());
```

### MCP

在装好 FeedMCP 的 AI 里，调用 `call` 工具：

```json
{
  "endpoint": "similarweb.sites.audience.get",
  "params": {
    "domain": "nike.com"
  },
  "max_price": "0.006"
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
        "platform": "similarweb",
        "dimension": "gender",
        "title": "Gender",
        "summary": null,
        "items": [
          {
            "label": "male",
            "value": null,
            "share": 0.55
          },
          {
            "label": "female",
            "value": null,
            "share": 0.45
          }
        ]
      },
      {
        "platform": "similarweb",
        "dimension": "age",
        "title": "Age",
        "summary": null,
        "items": [
          {
            "label": "25-34",
            "value": null,
            "share": 0.4
          },
          {
            "label": "35-44",
            "value": null,
            "share": 0.25
          },
          {
            "label": "18-24",
            "value": null,
            "share": 0.2
          },
          {
            "label": "45-54",
            "value": null,
            "share": 0.1
          },
          {
            "label": "55+",
            "value": null,
            "share": 0.05
          }
        ]
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "has_more": false
  },
  "warnings": [],
  "meta": {
    "endpoint": "similarweb.sites.audience.get",
    "platform": "similarweb",
    "fetched_at": "2026-11-19T08:00:00.000Z",
    "source": "FeedMCP",
    "catalog_revision": "a0cc8800aa84cbc8",
    "billing": {
      "charged": true,
      "amount": "0.006",
      "currency": "USD",
      "balance": "9.98"
    }
  }
}
```

出错时的格式见 [错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：每个错误都写明扣没扣钱（`charged`）和能不能重试（`retry`）。

## Similarweb的其他接口

- [Similarweb 网站流量](https://feedmcp.com/zh/apis/similarweb/sites/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.006
- [Similarweb 同类网站](https://feedmcp.com/zh/apis/similarweb/sites/similar/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)：$0.003

## 常见问题

### Similarweb 网站受众接口多少钱？

成功取到数据一次 $0.006。对象不存在、没取到数据、参数错误、平台出错、超时都不收费。

### 需要平台账号吗？

不需要，只取公开数据。

### ID 或链接怎么找？

传网站域名，例如 nike.com；也可以直接传这个网站的任意链接。

### 怎么取更多条？

返回里有 `page.next_cursor` 时，把它作为 `cursor` 参数传回来取下一页。每一页单独计费。

### 怎么在 AI 里用？

装好 [MCP](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) 后直接说你要什么，AI 会调用 `similarweb.sites.audience.get`。

---

网页版: https://feedmcp.com/zh/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis

---

> 在线文档：[https://feedmcp.com/zh/apis/similarweb/sites/audience/get/](https://feedmcp.com/zh/apis/similarweb/sites/audience/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-apis)
