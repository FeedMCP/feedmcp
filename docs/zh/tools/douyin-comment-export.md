---
title: "抖音评论导出（免费）：免登录导出 CSV / Excel，支持楼中楼与 AI 分析 | FeedMCP"
description: "粘贴抖音分享口令、v.douyin.com 短链或视频链接，免登录免费导出前 20 条评论（CSV / Excel / Markdown / AI 脱敏）。进入控制台完整导出与楼中楼仅 $0.003/页，送 $0.10 可按每页 20 条约导 660 条。"
canonical: "https://feedmcp.com/zh/tools/douyin-comment-export/"
---
# 抖音评论导出（免费）

粘贴抖音分享口令、v.douyin.com 短链或视频链接，免登录免费导出前 20 条评论（CSV / Excel / Markdown / AI 脱敏）。进入控制台完整导出与楼中楼仅 $0.003/页，送 $0.10 可按每页 20 条约导 660 条。

## 核心能力

- **免登录免费导出前 20 条**：支持抖音 App 分享口令、`v.douyin.com` 短链、`douyin.com/video/...` 链接或 19 位视频 ID，每网络每天免费 3 次（24 小时内同视频缓存不计次数）
- **超低单价完整导出**：登录后按页导出 100 / 500 / 1,000 / 3,000 条或全部评论与楼中楼，标准价仅 **$0.003/页**（新用户送 $0.10 试用金可导约 **33 页 ≈ 660 条评论**），失败不收费
- **多种导出格式**：UTF-8 BOM CSV（Excel 打开不乱码）、Excel、Markdown，支持 **AI 脱敏模式**（自动去昵称和用户 ID）一键喂给 ChatGPT / Claude / DeepSeek
- **批量脚本**：官方 Python SDK [FeedMCP/feedmcp-python](https://github.com/FeedMCP/feedmcp-python) 内置抖音搜索与评论导出 CSV 完整示例

## 同源接口

- [抖音视频评论 API](https://feedmcp.com/zh/apis/douyin/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.003/页）

- [抖音评论楼中楼回复 API](https://feedmcp.com/zh/apis/douyin/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.003/页）

- [抖音 Python 采集与评论导出教程](https://feedmcp.com/zh/guides/douyin-api-python/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)

## 常见问题

### 不用登录抖音、不装浏览器插件真的能导出评论吗？

不需要。你无需登录抖音账号、无需提取 Cookie，也不需要安装任何浏览器插件。把抖音 App 分享口令、v.douyin.com 短链、网页视频链接或 19 位视频 ID 粘贴进来，即可免登录免费预览并导出前 20 条一级评论。

### 导出全部几千条抖音评论要多少钱？

抖音评论接口标准价仅 $0.003/页（约 20 条/页），二级楼中楼同样是 $0.003/页，失败或空页不收费。新用户注册即送 $0.10 试用金（无需绑卡），光试用金就能免费导出 33 页（约 660 条评论）；导出 1,000 条完整一级评论仅约 $0.15 USD。

### 导出结果里包含哪些字段？能直接丢给 AI 分析用户痛点吗？

默认包含评论层级（一级评论/二级回复）、评论者昵称、IP 属地、评论正文、点赞数、回复数与发布时间，支持一键导出 UTF-8 BOM CSV（Excel 双击不乱码）、Excel（.xls）和 Markdown。勾选「AI 脱敏模式」会自动隐藏昵称和用户 ID，点「复制给 AI」即可直接粘进 ChatGPT / Claude / DeepSeek 提炼产品槽点和购买顾虑。

### 要批量导出几十条竞品抖音视频评论怎么办？

可直接用官方 Python SDK（pip install feedmcp-sdk）的 iter_items() 自动翻页导出 CSV，或接入 FeedMCP MCP Server（https://api.feedmcp.com/mcp）让 Claude / Cursor / Codex 批量抓评论并自动汇总对比报告。

---

网页版: https://feedmcp.com/zh/tools/douyin-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools

---

> 在线文档：[https://feedmcp.com/zh/tools/douyin-comment-export/](https://feedmcp.com/zh/tools/douyin-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
