---
title: "B 站评论导出（免费）：免登录导出哔哩哔哩视频评论 CSV / Excel | FeedMCP"
description: "粘贴 B 站视频链接、b23.tv 短链或 BV 号，免登录免费导出前 20 条一级评论（昵称、正文、时间、点赞、回复数），支持 CSV / Excel / Markdown 与一键复制给 AI 分析。全量导出每页 $0.003，失败不收费。"
canonical: "https://feedmcp.com/zh/tools/bilibili-comment-export/"
---
# B 站评论导出（免费）

粘贴 B 站视频链接、b23.tv 短链或 BV 号，免登录免费导出前 20 条一级评论（昵称、正文、时间、点赞、回复数），支持 CSV / Excel / Markdown 与一键复制给 AI 分析。全量导出每页 $0.003，失败不收费。

## 能做什么

- **免登录免 Cookie 导出前 20 条一级评论**：支持 `bilibili.com/video/BV...`、`b23.tv` 短链（含 App 整段分享文案）与 BV 号，每网络每天免费 3 次，24 小时内同视频命中缓存不计次
- **按热度筛选观众口碑**：按最多点赞、最多回复或最新发布排序，快速定位高赞吐槽与真实需求
- **多格式下载与 AI 复盘**：一键导出 CSV（Excel 不乱码）、Excel、Markdown，或复制给 AI 总结观众反馈
- **导出全部评论和楼中楼**：登录后在控制台选条数或「全部」（$0.003/页，失败不收费）；要批导多个视频，用开源脚本 [bilibili-comments-export](https://github.com/FeedMCP/bilibili-comments-export)

## 同源接口与工具

- [B 站视频评论列表 API](https://feedmcp.com/zh/apis/bilibili/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.003/页）

- [B 站楼中楼回复 API](https://feedmcp.com/zh/apis/bilibili/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.003/页）

- [开源全量批导 CLI：FeedMCP/bilibili-comments-export](https://github.com/FeedMCP/bilibili-comments-export)

- [B 站今日热搜榜（免费）](https://feedmcp.com/zh/tools/hot-search/bilibili/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)

## 常见问题

### 不登录 B 站、不用 SESSDATA 能导出视频评论吗？

能。不需要登录 B 站账号、不用提取 SESSDATA Cookie、也不用折腾 WBI 签名或 412 风控。粘贴 bilibili.com/video/BV... 链接、App 分享的 b23.tv 短链或 BV 号，就能免费导出前 20 条一级评论。

### 导出一个视频的全部评论和楼中楼回复要多少钱？

评论列表接口每页 $0.003（约 20 条一级评论），楼中楼回复每页 $0.003，失败不收费。导出 1,000 条评论大约 50 页、约 $0.15；注册即送 $0.10 试用金（无需绑卡），也可配合开源 CLI 工具 bilibili-comments-export 一键批导。

### 导出的文件包含哪些字段？支持哪些格式？

包含评论时间、评论者昵称、评论正文、点赞数、回复数与评论 ID。支持一键下载 CSV（带 UTF-8 BOM，Excel 打开不乱码）、Excel（.xls）、Markdown，或直接复制脱敏分析提示词交给 ChatGPT / Claude / DeepSeek 提炼观众口碑与痛点。

### 免费额度是多少？同一条视频重复导出会扣次数吗？

每个网络每天免登录免费导出 3 次；24 小时内已被导过的视频会直接命中缓存，不消耗当日次数。要导一个视频的全部评论和楼中楼，登录后在控制台直接导；要批量导多个 BV 号，可以用开源命令行脚本。

---

网页版: https://feedmcp.com/zh/tools/bilibili-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools

---

> 在线文档：[https://feedmcp.com/zh/tools/bilibili-comment-export/](https://feedmcp.com/zh/tools/bilibili-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
