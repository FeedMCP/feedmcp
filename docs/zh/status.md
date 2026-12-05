---
title: "运行状态 | FeedMCP"
description: "各平台接口现在是否正常，根据最近 30 分钟的调用结果计算。"
canonical: "https://feedmcp.com/zh/status/"
---
# 运行状态

根据最近 30 分钟的真实调用结果计算，每 10 分钟更新一次。只统计平台和我们自己的错误，不算参数错误。

<div id="platform-status" class="grid" data-api="https://api.feedmcp.com" aria-live="polite"><p class="muted">加载中……</p></div>

| 状态 | 含义 |
| --- | --- |
| 正常 | 错误率 10% 以下 |
| 部分受影响 | 错误率 10%–50%，可以重试 |
| 不可用 | 错误率超过 50% |
| 暂无数据 | 最近没有调用 |

机器可读：`GET https://api.feedmcp.com/v1/catalog/status`（免费，不要 Key）。

---

网页版: https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site

---

> 在线文档：[https://feedmcp.com/zh/status/](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
