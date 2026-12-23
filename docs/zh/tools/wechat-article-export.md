---
title: "微信公众号文章导出：历史文章批量下载、转 Markdown、查阅读数和点赞在看 | FeedMCP"
description: "粘贴微信公众号文章链接，一键查阅读数、点赞、在看、分享、收藏与互动率（辅助查刷量），或转纯净 Markdown / TXT 喂给 AI 与 Obsidian；支持批量导出公众号历史文章。"
canonical: "https://feedmcp.com/zh/tools/wechat-article-export/"
---
# 公众号文章导出 Markdown & 阅读数查询

粘贴微信公众号文章链接，一键查阅读数、点赞、在看、分享、收藏与互动率（辅助查刷量），或转纯净 Markdown / TXT 喂给 AI 与 Obsidian；支持批量导出公众号历史文章。

## 核心功能

- **6 项互动数据 & 刷量诊断**：输入 `mp.weixin.qq.com/s/...` 链接，获取阅读数、点赞数、在看数、分享数、收藏数、评论数，自动计算点赞率、在看率与转藏率，一键导出 CSV / Excel（`wechat_mp.articles.stats`，**$0.03/篇**）
- **正文转纯净 Markdown / 喂 AI**：自动提取标题、作者、公众号、发布时间与完整正文，下载 `.md` / `.txt` 或一键复制给 ChatGPT / Claude / DeepSeek（`wechat_mp.articles.get`，**$0.03/篇**）
- **免登录体验**：每网络每天免费试查 2 次，24 小时内同一篇文章命中缓存不计次数
- **批量导出整个公众号历史文章**：支持按账号名翻页拉取全部历史文章与阅读数据（`wechat_mp.accounts.articles.list`，**$0.03/页**），配套开源 CLI 仓库 [FeedMCP/wechat-article-export](https://github.com/FeedMCP/wechat-article-export)

## 同源接口

- [公众号文章阅读数/互动数据 API](https://feedmcp.com/zh/apis/wechat_mp/articles/stats/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.03/篇）

- [公众号文章正文提取 API](https://feedmcp.com/zh/apis/wechat_mp/articles/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.03/篇）

- [公众号历史文章列表 API](https://feedmcp.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.03/页）

## 常见问题

### 粘贴公众号文章链接能查到哪些数据？怎么辅助判断有没有刷量？

本工具调用 wechat_mp.articles.stats 获取文章的 6 项公开互动数据（阅读数、点赞数、在看数、分享数、收藏数、精选评论数），并自动计算点赞率（点赞/阅读）、在看率（在看/阅读）和分享收藏比。投放复盘时，如果文章阅读很高但点赞率、在看率和收藏数异常偏低，就能一眼识别异常流量。

### 导出公众号文章为 Markdown 会保留排版吗？可以直接喂给 AI 或放进 Obsidian 吗？

会。导出的纯净 Markdown 会自动去掉公众号底部广告、关注引导卡片和多余空行，保留标题、公众号来源、发布时间、小节标题、列表与正文段落，可直接下载 .md 文件导入 Obsidian / Notion，或点「复制给 AI」喂给 ChatGPT / Claude / DeepSeek 做研报摘要。

### 免登录免费试查有次数限制吗？之后怎么收费？

免登录每网络每天可免费试查 2 次（24 小时内同一篇文章命中缓存不计次数）。登录 FeedMCP 账号后，查询 6 项阅读数据 $0.03/篇、提取全文 Markdown $0.03/篇、拉取公众号历史文章列表 $0.03/页，失败或未获取到数据不收费；新用户注册送 $0.10 试用额度，无需绑卡。

### 如何一次性批量导出一个公众号过去几百篇历史文章？

进入控制台的「数据导出」，选择公众号批量，确认公众号和预算后直接下载。也可以使用开源的零依赖命令行工具 GitHub FeedMCP/wechat-article-export（支持按公众号名称自动解析账号、批量导出历史文章列表 Excel/CSV、可选附带每篇阅读数/点赞数/在看数与正文 Markdown、支持断点续传），无需微信扫码或抓包 Cookie。

---

网页版: https://feedmcp.com/zh/tools/wechat-article-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools

---

> 在线文档：[https://feedmcp.com/zh/tools/wechat-article-export/](https://feedmcp.com/zh/tools/wechat-article-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
