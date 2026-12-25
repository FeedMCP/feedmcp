---
title: "视频号评论导出（免费）：贴分享链接导出视频号评论到 Excel | FeedMCP"
description: "在微信里复制视频号视频的链接，贴进来就能免费导出前 20 条评论：内容、时间、评论者、点赞和回复数，存成 Excel、CSV 或 Markdown，不用登录微信。登录后可以导出全部评论，每页 $0.03（约 20 条），失败不收费。"
canonical: "https://feedmcp.com/zh/tools/wechat-channels-comment-export/"
---
# 视频号评论导出（免费）

在微信里复制视频号视频的链接，贴进来就能免费导出前 20 条评论：内容、时间、评论者、点赞和回复数，存成 Excel、CSV 或 Markdown，不用登录微信。登录后可以导出全部评论，每页 $0.03（约 20 条），失败不收费。

免费部分：前 20 条评论。每个网络每天免费 3 次，24 小时内查过的不计次数。

## 能用来做什么

- **看竞品视频号的用户在问什么**：价格、门店、怎么买，这些问题直接就是选题和话术
- **直播和投放后的复盘**：把一条视频的评论存成表格，分好评、疑问和投诉
- **判断合作达人的互动质量**：看评论内容，比只看点赞数可靠

## 链接在哪里复制

在微信里打开这条视频，点分享，选「复制链接」，会得到 https://weixin.qq.com/sph/ 开头的链接，连同前后的文字一起贴进来也行。纯数字的作品 ID 也能认。

## 导出的表里有哪些列

| 列名 | 是什么 |
| --- | --- |
| 评论时间 | 中文页面是北京时间 |
| 评论者 | 评论者的微信或视频号昵称 |
| 评论内容 | 评论原文，带表情 |
| 点赞、回复 | 这条评论的点赞数，和它下面的回复条数 |
| 评论 ID | 用来通过接口取这条评论下的回复 |

## 导出这条视频的全部评论

在控制台按页导出，每页 $0.03（约 20 条）。开始前会显示预计费用，还能设花费上限；注册送 $0.10，不用绑卡。

| 导出条数 | 页数 | 费用 |
| --- | --- | --- |
| 100 | 约 5 页 | $0.15 |
| 500 | 约 25 页 | $0.75 |
| 1,000 | 约 50 页 | $1.50 |
| 5,000 | 约 250 页 | $7.50 |

## 相关接口和工具

- [视频号作品评论](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.03/页）
- [视频号评论的回复](https://feedmcp.com/zh/apis/wechat_channels/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.025/页）
- [按关键词搜视频号](https://feedmcp.com/zh/apis/wechat_channels/videos/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.03/页）
- [视频号作品导出](https://feedmcp.com/zh/tools/wechat-channels-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
- [公众号文章导出](https://feedmcp.com/zh/tools/wechat-article-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
- [全部在线工具](https://feedmcp.com/zh/tools/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)

## 常见问题

### 视频号的评论可以导出吗？

可以。把视频号视频的分享链接贴到上面，免费导出前 20 条；登录后能按页导出全部评论，每页 $0.03，约 20 条。只要视频是公开的就行，不需要是自己的号。

### 视频号视频的链接在哪里复制？

在微信里打开视频，点分享，选「复制链接」。链接以 https://weixin.qq.com/sph/ 开头，直接整段粘贴，工具会自己认出是哪条视频。

### 导出 500 条视频号评论要多少钱？

大约 25 页，$0.75。每页 $0.03，约 20 条，失败不收费，没有月费。

### 评论下面的回复能取到吗？

可以用接口取：把评论 ID 和作品 ID 传给「视频号评论的回复」接口，每页 $0.025。表里的「回复」一列会告诉你哪些评论下面有讨论。

---

网页版: https://feedmcp.com/zh/tools/wechat-channels-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools

---

> 在线文档：[https://feedmcp.com/zh/tools/wechat-channels-comment-export/](https://feedmcp.com/zh/tools/wechat-channels-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
