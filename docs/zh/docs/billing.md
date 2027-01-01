---
title: "计费 | FeedMCP 文档"
description: "什么时候扣费、怎么限定花费、怎么避免重复扣费。"
canonical: "https://feedmcp.com/zh/docs/billing/"
---
[文档](../docs.md)


# 计费

成功才扣费，每次返回的 `meta.billing` 和响应头 `X-Charged` 都写明扣没扣钱。完整价格见[定价](https://feedmcp.com/zh/pricing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)。

## 什么时候扣费

- 成功取到数据：按接口标价扣一次
- 搜索的空结果：也扣（空结果也是一个答案），小红书笔记搜索除外
- 热榜是空的：不扣，按平台出错处理，可以重试
- 部分 SEO 接口（关键词、外链、热度走势等）没有数据：也扣，接口页上都写明了
- 其他接口没取到数据、对象不存在：不扣
- 参数错误、平台出错、超时：不扣
- 列表每页单独扣

## 按条计费

少数接口（`x.posts.quotes.list`、`x.users.mentions.list`、`x.posts.thread.list`、`x.users.search`、`jd.products.skus.list`）按返回的条数收费：每条单价 × 条数，每次不低于下限、不高于上限，价格写成「$0.0005/条（每次 $0.0005–0.01）」。调用时先按上限预扣，拿到结果后按实际条数扣，多的马上退回。返回的 `meta.billing` 里 `unit` 是 `item`，`items` 是这次的条数，`amount` 是实际扣的钱。用 X-Max-Price 时按上限比较。

部分接口有多个价格档位。没有传最高价时，系统可在余额和 Key 限额内自动切换，试用账户可能优先使用较贵的稳定线路。仅接受基础价时，将限价设为目录中的基础价。跨平台搜索对整次请求限价。

## X-Max-Price

在请求头里写你这次最多愿意付多少美元，价格超过就不调用、不收费：

```http
X-Max-Price: 0.01
```

## Idempotency-Key

网络断了要重试时，带上同一个 `Idempotency-Key`。24 小时内同一把 Key、同一个 Idempotency-Key、同一个请求只算一次，第二次直接返回第一次的结果（响应头 `Idempotent-Replayed: true`）。同一个 Idempotency-Key 用在不同请求上会返回 409。

```http
Idempotency-Key: 3b8c4d2e-…
```

## 花费上限

在[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)给每把 Key 设上限，花到上限后这把 Key 的调用返回 `key_spend_cap_reached`，其他 Key 不受影响。

## 余额不足

返回 402 `insufficient_balance`，带 `top_up_url`。脚本和 AI 遇到它应该停下来，不要反复重试。

---

网页版: https://feedmcp.com/zh/docs/billing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs
