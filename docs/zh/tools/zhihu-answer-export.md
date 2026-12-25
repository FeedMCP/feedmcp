---
title: "知乎回答导出（免费）：导出问题下的回答全文到 Excel / Markdown | FeedMCP"
description: "粘贴知乎问题链接，不用登录知乎就能免费导出排在最前面的 20 条回答：全文、回答者、赞同、评论和收藏数，存成 Excel、CSV 或 Markdown。登录后还能按最新排序再取 20 条，每次 $0.003，失败不收费。"
canonical: "https://feedmcp.com/zh/tools/zhihu-answer-export/"
---
# 知乎回答导出（免费）

粘贴知乎问题链接，不用登录知乎就能免费导出排在最前面的 20 条回答：全文、回答者、赞同、评论和收藏数，存成 Excel、CSV 或 Markdown。登录后还能按最新排序再取 20 条，每次 $0.003，失败不收费。

免费部分：前 20 条回答全文。每个网络每天免费 3 次，24 小时内查过的不计次数。

## 能用来做什么

- **快速看完一个问题**：把前 20 条回答的全文交给 AI，要一份各方观点的对比
- **选题和写作素材**：高赞回答的结构和案例，存成 Markdown 随时翻
- **看口碑**：「某某产品怎么样」这类问题，按赞同排序看大家最认可哪种说法

## 链接在哪里复制

电脑或手机上打开知乎问题，复制 zhihu.com/question/ 开头的链接；从某条回答里复制的链接（带 /answer/）也行，工具会认出它属于哪个问题。

## 导出的表里有哪些列

| 列名 | 是什么 |
| --- | --- |
| 回答时间 | 中文页面是北京时间 |
| 回答者 | 知乎昵称 |
| 回答全文 | 完整正文，网页表格里只显示开头，下载的文件里是全文 |
| 赞同、评论、收藏 | 这条回答的三项互动数 |
| 链接 | 回答的网址 |

## 再取最新的 20 条回答，或者免费次数用完后继续

在控制台选「最新发布」，取这个问题下最新的 20 条回答，每次 $0.003；注册送 $0.10，够取 33 次，不用绑卡。

## 相关接口和工具

- [知乎问题下的回答](https://feedmcp.com/zh/apis/zhihu/questions/answers/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.003/页）
- [知乎回答的评论](https://feedmcp.com/zh/apis/zhihu/answers/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.003/页）
- [按关键词搜知乎](https://feedmcp.com/zh/apis/zhihu/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.003/页）
- [知乎热榜和 90 天历史（免费）](https://feedmcp.com/zh/tools/hot-search/zhihu/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
- [全部在线工具](https://feedmcp.com/zh/tools/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)

## 常见问题

### 怎么把知乎回答导出成 Excel 或 Markdown？

把问题链接贴到上面，点「免费导出」，再选下载 Excel、CSV 或 Markdown。文件里是回答的全文，带回答者、赞同、评论和收藏数。

### 一个问题能导出多少条回答？

两种排序各 20 条：默认排序的前 20 条，和最新的 20 条，合起来最多 40 条。网页上免费的是默认排序的 20 条，最新的在控制台取，每次 $0.003。

### 需要知乎账号吗？

不需要。贴链接就能用，不装插件，也不用给 Cookie。只能取公开问题下的公开回答，盐选等付费内容取不到。

### 回答下面的评论能导出吗？

可以用接口取：把回答 ID 传给「知乎回答的评论」接口，每页 $0.003。回答 ID 就是回答链接里 /answer/ 后面的数字。

---

网页版: https://feedmcp.com/zh/tools/zhihu-answer-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools

---

> 在线文档：[https://feedmcp.com/zh/tools/zhihu-answer-export/](https://feedmcp.com/zh/tools/zhihu-answer-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
