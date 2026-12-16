---
title: "小红书评论导出（免费）：免登录导出 CSV / Excel，支持楼中楼与 AI 分析 | FeedMCP"
description: "粘贴小红书笔记链接或分享文案，免登录免费导出前 20 条一级评论（CSV / Excel / Markdown / AI 脱敏格式）；登录后可翻页导出全部评论与二级楼中楼，每页 $0.03，失败不收费。"
canonical: "https://feedmcp.com/zh/tools/xiaohongshu-comment-export/"
---
# 小红书评论导出（免费）

粘贴小红书笔记链接或分享文案，免登录免费导出前 20 条一级评论（CSV / Excel / Markdown / AI 脱敏格式）；登录后可翻页导出全部评论与二级楼中楼，每页 $0.03，失败不收费。

## 核心能力

- **免登录免费导出前 20 条**：粘贴 `xiaohongshu.com/explore/...`、`xhslink.com/...` 或 24 位笔记 ID，每网络每天免费 3 次（24 小时内同笔记缓存不计次数）
- **进入控制台完整导出与楼中楼**：支持 100 / 500 / 1000 / 3000 条或全量翻页，可选抓取二级回复（自动跳过 0 回复评论），标准价 **$0.03/页**，失败或空页不收费
- **多种导出格式**：Excel（`.xlsx`）、CSV（UTF-8 BOM 不乱码）、Markdown，以及 **AI 脱敏模式**（去除昵称与 ID，直接喂给 ChatGPT / Claude / DeepSeek 做口碑痛点分析）
- **批量脚本**：开源零依赖 CLI 见 [FeedMCP/xiaohongshu-comments-export](https://github.com/FeedMCP/xiaohongshu-comments-export)

## 同源接口

- [小红书笔记评论 API](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.03/页）

- [小红书评论回复（楼中楼）API](https://feedmcp.com/zh/apis/xiaohongshu/notes/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.03/页）

## 常见问题

### 真的不用登录小红书、不用装插件就能导出吗？

不需要。你不需要登录小红书，也不用安装任何 Chrome 插件，不会触发账号风控或封号。粘贴公开笔记链接或分享文案即可免费导出前 20 条一级评论。

### 免费版和登录后完整导出有什么区别？

免登录可免费导出首页一级评论（最多 20 条），每个网络每天可免费导 3 次（24 小时内同一笔记命中缓存不计次数）。登录 FeedMCP 账号后，可按页导出 500、1000、3000 条乃至全部评论，并支持勾选「楼中楼二级回复」，自动备用最高 $0.10/页，基础价 $0.03/页 从余额扣费（注册即送 $0.10 试用额度，失败或空页不收费）。

### 导出的文件可以直接给 Excel 或 ChatGPT / Claude 分析吗？

可以。支持一键下载 UTF-8 BOM 格式的 CSV（Excel 直接双击打开不乱码）、Excel（.xlsx）工作簿、Markdown，以及「AI 脱敏模式」（自动去掉评论者昵称和用户 ID，一键复制或下载直接喂给 ChatGPT / Claude / DeepSeek 总结用户痛点与购买顾虑）。

### 需要批量导出几十篇笔记或定时跑脚本怎么办？

可以直接使用我们的零依赖开源 CLI 工具 GitHub FeedMCP/xiaohongshu-comments-export，或用 pip install feedmcp-sdk 调用同源 API / MCP 接口。

---

网页版: https://feedmcp.com/zh/tools/xiaohongshu-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools

---

> 在线文档：[https://feedmcp.com/zh/tools/xiaohongshu-comment-export/](https://feedmcp.com/zh/tools/xiaohongshu-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
