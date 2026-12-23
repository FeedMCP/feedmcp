---
title: "FeedMCP 运行状态：21 个平台、194 个接口实时可用率与状态说明 | FeedMCP"
description: "查看 FeedMCP 21 个社媒与广告平台、194 个接口的实时运行状态与可用性（小红书、抖音、微信公众号、微博、B 站、TikTok、YouTube、X 等），每 10 分钟基于真实调用更新，支持自动重试与多线路兜底，失败调用扣费 $0.00。"
canonical: "https://feedmcp.com/zh/status/"
---
# FeedMCP 运行状态

根据最近 30 分钟的真实调用结果计算，每 10 分钟更新一次。只统计平台侧和我们自己的错误，不计入参数错误。

共监控 **21 个平台、194 个接口**：当前 **15 / 21 个平台正常**（已观测平台实时正常率 **83.3%**，15/18），3 个部分受影响；最近检查：2026-12-23 21:50 (UTC+8)；失败调用扣费 **$0.00**。

| 平台 | 接口数 | 实时状态 | 最近检查 |
| --- | --- | --- | --- |
| [TikTok](https://feedmcp.com/zh/apis/tiktok/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 15 | 正常 | 2026-12-23 20:46 (UTC+8) |
| [YouTube](https://feedmcp.com/zh/apis/youtube/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 8 | 正常 | 2026-12-23 18:44 (UTC+8) |
| [Instagram](https://feedmcp.com/zh/apis/instagram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 9 | 正常 | 2026-12-23 18:52 (UTC+8) |
| [X（Twitter）](https://feedmcp.com/zh/apis/x/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 21 | 正常 | 2026-12-23 21:20 (UTC+8) |
| [Threads](https://feedmcp.com/zh/apis/threads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 5 | 部分受影响 | 2026-12-23 16:38 (UTC+8) |
| [Telegram](https://feedmcp.com/zh/apis/telegram/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | 正常 | 2026-12-19 01:53 (UTC+8) |
| [Reddit](https://feedmcp.com/zh/apis/reddit/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 6 | 正常 | 2026-12-23 16:38 (UTC+8) |
| [LinkedIn](https://feedmcp.com/zh/apis/linkedin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 8 | 暂无近期样本 | 2026-12-23 21:50 (UTC+8) |
| [Facebook](https://feedmcp.com/zh/apis/facebook/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 5 | 正常 | 2026-12-23 18:44 (UTC+8) |
| [Pinterest](https://feedmcp.com/zh/apis/pinterest/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | 暂无近期样本 | 2026-12-23 21:50 (UTC+8) |
| [Meta 广告库](https://feedmcp.com/zh/apis/meta/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 5 | 正常 | 2026-12-18 17:02 (UTC+8) |
| [Google 广告透明中心](https://feedmcp.com/zh/apis/google/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | 暂无近期样本 | 2026-12-23 21:50 (UTC+8) |
| [小红书](https://feedmcp.com/zh/apis/xiaohongshu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 22 | 正常 | 2026-12-23 20:02 (UTC+8) |
| [抖音](https://feedmcp.com/zh/apis/douyin/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 29 | 正常 | 2026-12-23 21:50 (UTC+8) |
| [快手](https://feedmcp.com/zh/apis/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 8 | 正常 | 2026-12-23 19:50 (UTC+8) |
| [微信公众号](https://feedmcp.com/zh/apis/wechat_mp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 8 | 正常 | 2026-12-23 21:00 (UTC+8) |
| [视频号](https://feedmcp.com/zh/apis/wechat_channels/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 7 | 部分受影响 | 2026-12-23 20:15 (UTC+8) |
| [微信搜一搜](https://feedmcp.com/zh/apis/wechat/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 3 | 正常 | 2026-12-23 19:45 (UTC+8) |
| [微博](https://feedmcp.com/zh/apis/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 8 | 正常 | 2026-12-23 20:10 (UTC+8) |
| [知乎](https://feedmcp.com/zh/apis/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 10 | 部分受影响 | 2026-12-23 19:52 (UTC+8) |
| [B 站](https://feedmcp.com/zh/apis/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) | 8 | 正常 | 2026-12-23 19:50 (UTC+8) |

## 状态口径说明

| 状态 | 含义 |
| --- | --- |
| 正常 | 最近 30 分钟平台侧与服务侧错误率 10% 以下 |
| 部分受影响 | 错误率 10%–50%，系统会自动重试，建议带 Idempotency-Key 重试 |
| 不可用 | 错误率超过 50%，暂停高频任务并等待恢复 |
| 暂无数据 | 最近 30 分钟内没有收到调用样本 |

## 稳定性与零风险计费保障

| 机制 | 具体行为 |
| --- | --- |
| 自动重试与多线路切换 | 单次请求遇到平台瞬时风控或超时自动重试；高频核心接口（如小红书搜索与详情、公众号文章）支持多条采集线路自动兜底切换。 |
| 失败调用扣费 $0.00 | 参数错误、平台报错、上游超时、对象不存在均立即退回预扣金额，返回 `charged: false`。 |
| 24 小时幂等与限价护栏 | 重试时带同一 `Idempotency-Key` 绝不重复扣费；配合单 Key 花费上限与 `X-Max-Price` 杜绝失控消耗。 |

机器可读实时接口：`GET https://api.feedmcp.com/v1/catalog/status`（免费，不需要 API Key）。

## 常见问题

### FeedMCP 的小红书、微信公众号、抖音等接口稳定吗？怎么看实时状态？

本页每 10 分钟基于最近 30 分钟的真实调用结果更新 21 个平台、194 个接口的状态，也可直接免 Key 调用 `GET https://api.feedmcp.com/v1/catalog/status` 获取实时 JSON。遇到平台瞬时风控或超时会自动重试，核心高频接口配置多条备用线路自动切换。

### 平台接口临时波动、超时或报错时会扣费吗？

不会，失败调用一律扣费 $0.00。无论是平台侧错误、上游超时、对象不存在还是服务异常，预扣额度会立即退回，返回中明确标记 `charged: false` 和 `retry` 重试建议。

### 如何在脚本或 AI Agent 里先检查平台可用状态再调用？

调用免费接口 `GET https://api.feedmcp.com/v1/catalog/status`（无需 API Key），检查目标平台的 `state` 字段（`normal` / `degraded` / `down` / `unknown`）和 `checked_at` 时间戳；同时建议配合 `Idempotency-Key` 与 `X-Max-Price` 控制重试与预算。

---

网页版: https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site

---

> 在线文档：[https://feedmcp.com/zh/status/](https://feedmcp.com/zh/status/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-site)
