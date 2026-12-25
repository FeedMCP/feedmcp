---
title: "抖音博主作品导出（免费）：免登录导出作品列表 CSV / Excel | FeedMCP"
description: "粘贴抖音博主主页链接、分享短链或 sec_uid，免登录免费导出最近 20 条作品的标题、发布时间、时长、点赞、评论、分享、收藏（CSV / Excel / Markdown）。全量导出每页 $0.003，失败不收费。"
canonical: "https://feedmcp.com/zh/tools/douyin-creator-videos-export/"
---
# 抖音博主作品导出（免费）

粘贴抖音博主主页链接、分享短链或 sec_uid，免登录免费导出最近 20 条作品的标题、发布时间、时长、点赞、评论、分享、收藏（CSV / Excel / Markdown）。全量导出每页 $0.003，失败不收费。

## 能做什么

- **免登录导出最近 20 条作品**：支持博主主页链接、`v.douyin.com` 主页分享短链和 `sec_uid`，每个网络每天免费 3 次，同一博主 24 小时内重复查看不计次数
- **竞品与达人分析**：按点赞、评论、分享、收藏排序，看博主最近哪条爆了、多久更新一次
- **导出格式**：CSV（Excel 打开不乱码）、Excel、Markdown，或一键复制给 AI 总结选题规律
- **导出全部**：登录后在控制台选条数或「全部」，每页 $0.003（约 20 条），失败不收费

## 同源接口

- [抖音博主作品列表 API](https://feedmcp.com/zh/apis/douyin/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.003/页）

- [抖音博主资料 API](https://feedmcp.com/zh/apis/douyin/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.003/次）

- [抖音评论导出（免费）](https://feedmcp.com/zh/tools/douyin-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)

## 常见问题

### 不登录抖音能导出博主的全部作品吗？

能。不用登录抖音、不用 Cookie、不装插件。粘贴博主主页链接（douyin.com/user/...）、主页分享出来的 v.douyin.com 短链或 sec_uid，就能免费导出最近 20 条作品。要导出全部作品，登录后在控制台的「数据导出」里选条数或「全部」就行，不用写代码。

### 导出全部作品要多少钱？

作品列表接口每页 $0.003（约 20 条），失败不收费。一个发了 500 条作品的博主大约 25 页，约 $0.075。注册送 $0.10 试用金，不用绑卡。

### 导出的表格里有哪些字段？

作品链接、标题文案、发布时间、时长、点赞、评论、分享、收藏，可下载 CSV（Excel 打开不乱码）、Excel 或 Markdown，也能一键复制给 AI 分析选题和爆款规律。抖音公开数据不提供播放量。

### 怎么拿到博主的 sec_uid？

打开博主主页，网址里 /user/ 后面那串 MS4wLjABAAAA 开头的就是；或者在 App 里点主页右上角「分享」复制链接直接粘贴。只知道名字的话，用抖音用户搜索接口（$0.003/次）先搜出来，资料接口 $0.003/次。

---

网页版: https://feedmcp.com/zh/tools/douyin-creator-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools

---

> 在线文档：[https://feedmcp.com/zh/tools/douyin-creator-videos-export/](https://feedmcp.com/zh/tools/douyin-creator-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
