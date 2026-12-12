---
title: "微信指数在线查询：查近 30 天逐日历史趋势与 CSV / Excel 导出 | FeedMCP"
description: "在电脑端输入品牌名或关键词，查询近 30 天每天的微信指数、日均/峰值/谷值并一键导出 CSV / Excel。按次计费 $0.10/次，新用户送 $0.10 免费试查，失败不收费。"
canonical: "https://feedmcp.com/zh/tools/wechat-index/"
---
# 微信指数在线查询（近 30 天逐日数据）

在电脑端输入品牌名或关键词，查询近 30 天每天的微信指数、日均/峰值/谷值并一键导出 CSV / Excel。按次计费 $0.10/次，新用户送 $0.10 免费试查，失败不收费。

## 能力与计费

- 输入任意品牌名、产品名或行业关键词，获取最近 30 天逐日微信指数
- 自动统计 30 天日均、最高峰值及日期、最低谷值及日期、近 7 天环比变化
- 支持一键下载 **CSV / Excel** 或复制 Markdown 给 AI 写消费投研/品牌声量周报
- 登录后从余额扣 **$0.10/次**（与 API 同价，失败不收费；新用户注册送 **$0.10** 刚好免费试查 1 次）

## 同源接口

- [微信指数 API 文档](https://feedmcp.com/zh/apis/wechat/index/history/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（`wechat.index.history`，每次 $0.10）

- [品牌声量周报实战指南（小红书 + 微博 + 公众号 + 微信指数）](https://feedmcp.com/zh/guides/brand-share-of-voice-wechat-index-api/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)

## 常见问题

### 微信指数是什么？它等于微信里的搜索次数吗？

不是。微信指数是微信官方基于「微信搜索（搜一搜）、公众号文章、朋友圈、视频号」等多场景综合计算的热度评分，不能直接换算为搜索次数或人数，也不能与抖音巨量算数、小红书蒲公英的指数直接比大小，适合做同一关键词的时间趋势分析，或多个品牌在同一周期内的横向对比。

### 在线查询怎么收费？有免费试用吗？

每次查询一个关键词最近 30 天逐日微信指数收费 $0.10（与 API 接口同价），失败或未收录不收费。新用户用邮箱注册 FeedMCP 即送 $0.10 试用额度（无需绑卡），刚好可以直接免费实测查询 1 次。

### 为什么不用小程序，还要用网页工具或 API 查微信指数？

微信官方小程序不支持导出 CSV / Excel，也不支持在电脑端做周报或批量对比几十个品牌词。本工具和同源 API（wechat.index.history）支持直接在电脑浏览器导出 CSV / Excel，或用 Python 脚本 / AI Agent 定期自动拉取。

### 支持一次查多个关键词并导出对比表吗？

可以。连续查询多个关键词后，本页会自动保留同一次会话的查询记录，支持在同一张折线图上切换查看，并把多个词合并导出到一份 CSV / Excel。批量监控建议直接使用 Python SDK（pip install feedmcp-sdk）。

---

网页版: https://feedmcp.com/zh/tools/wechat-index/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools

---

> 在线文档：[https://feedmcp.com/zh/tools/wechat-index/](https://feedmcp.com/zh/tools/wechat-index/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
