---
title: "小红书博主笔记导出（免费）：批量导出博主全部笔记到 Excel | FeedMCP"
description: "粘贴小红书博主的主页链接，不用登录小红书就能免费导出最近 20 篇笔记：发布时间、标题、类型、点赞数和笔记链接，存成 Excel、CSV 或 Markdown。登录后可以导出全部笔记，每页 $0.03（约 20 篇），失败不收费。"
canonical: "https://feedmcp.com/zh/tools/xiaohongshu-creator-notes-export/"
---
# 小红书博主笔记导出（免费）

粘贴小红书博主的主页链接，不用登录小红书就能免费导出最近 20 篇笔记：发布时间、标题、类型、点赞数和笔记链接，存成 Excel、CSV 或 Markdown。登录后可以导出全部笔记，每页 $0.03（约 20 篇），失败不收费。

免费部分：最近 20 篇笔记。每个网络每天免费 3 次，24 小时内查过的不计次数。

## 能用来做什么

- **拆解对标账号**：把全部标题按点赞排序，一眼看出哪类选题容易爆
- **挑达人**：看最近几十篇的点赞分布和更新频率，不被一两篇爆文带偏
- **盯竞品上新**：定期导一次，对比多出来的笔记就知道对方最近在推什么

## 链接在哪里复制

小红书 App 里打开博主主页，点右上角的分享，选「复制链接」，把 xhslink.com 链接或整段文字贴进来；网页版直接复制主页地址（xiaohongshu.com/user/profile/ 开头）。24 位用户 ID 也能认。

## 导出的表里有哪些列

| 列名 | 是什么 |
| --- | --- |
| 发布时间 | 中文页面是北京时间 |
| 标题和文案 | 笔记标题 |
| 类型 | 图文或视频 |
| 点赞 | 笔记的点赞数 |
| 链接 | 笔记网址，里面带着笔记 ID |

## 导出这个博主的全部笔记

在控制台按页导出，每页 $0.03（约 20 篇），从新到旧。开始前会显示预计费用，还能设花费上限；注册送 $0.10，不用绑卡。

| 导出条数 | 页数 | 费用 |
| --- | --- | --- |
| 50 | 约 3 页 | $0.09 |
| 100 | 约 5 页 | $0.15 |
| 300 | 约 15 页 | $0.45 |
| 1,000 | 约 50 页 | $1.50 |

## 相关接口和工具

- [小红书博主的笔记](https://feedmcp.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.03/页）
- [小红书笔记详情](https://feedmcp.com/zh/apis/xiaohongshu/notes/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.03/页）
- [小红书账号资料](https://feedmcp.com/zh/apis/xiaohongshu/users/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.03/页）
- [小红书评论导出](https://feedmcp.com/zh/tools/xiaohongshu-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
- [抖音博主作品导出](https://feedmcp.com/zh/tools/douyin-creator-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
- [全部在线工具](https://feedmcp.com/zh/tools/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)

## 常见问题

### 怎么批量导出一个小红书博主的全部笔记？

贴博主主页链接，先免费看最近 20 篇。要全部笔记就登录，在控制台选条数或「全部」，每页 $0.03，约 20 篇，导完可以下载 Excel 或 CSV。

### 能导出每篇笔记的正文、收藏和评论数吗？

笔记列表给的是标题、点赞、类型和时间。正文、收藏、评论和分享数在笔记详情里：用笔记详情接口逐篇取，每篇 $0.03，可以先按点赞挑出要看的几篇再取。

### 导出 200 篇笔记要多少钱？

大约 10 页，$0.30。失败不收费，没有月费，余额一直有效。

### 需要登录小红书吗？会不会封号？

不需要登录，不装插件，也不用给 Cookie，所以和你的小红书账号没有关系。只能取公开主页上的公开笔记。

---

网页版: https://feedmcp.com/zh/tools/xiaohongshu-creator-notes-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools

---

> 在线文档：[https://feedmcp.com/zh/tools/xiaohongshu-creator-notes-export/](https://feedmcp.com/zh/tools/xiaohongshu-creator-notes-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
