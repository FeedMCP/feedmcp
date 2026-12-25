---
title: "快手评论导出（免费）：贴视频链接导出快手评论到 Excel / CSV | FeedMCP"
description: "粘贴快手视频链接或 App 里的分享文字，不用登录快手就能免费导出前 20 条评论：内容、时间、评论者、点赞和回复数，存成 Excel、CSV 或 Markdown。登录后可以导出全部评论和楼中楼回复，每页 $0.003（约 20 条），失败不收费。"
canonical: "https://feedmcp.com/zh/tools/kuaishou-comment-export/"
---
# 快手评论导出（免费）

粘贴快手视频链接或 App 里的分享文字，不用登录快手就能免费导出前 20 条评论：内容、时间、评论者、点赞和回复数，存成 Excel、CSV 或 Markdown。登录后可以导出全部评论和楼中楼回复，每页 $0.003（约 20 条），失败不收费。

免费部分：前 20 条评论。每个网络每天免费 3 次，24 小时内查过的不计次数。

## 能用来做什么

- **看带货视频下的真实反馈**：价格、发货、质量这些问题，买过的人通常会在评论里说
- **找选题和常见疑问**：按点赞和回复数排序，挑出讨论最多的问题
- **给达人投放做参考**：合作前看看他的评论区是真实讨论，还是清一色的表情和口号

## 链接在哪里复制

快手 App 里点分享，选「复制链接」，把复制到的整段文字贴进来就行，工具会自己找出里面的 v.kuaishou.com 链接；网页版直接复制视频页地址。3x 开头的作品 ID 也能认。

## 导出的表里有哪些列

| 列名 | 是什么 |
| --- | --- |
| 评论时间 | 中文页面是北京时间 |
| 评论者 | 快手昵称 |
| 评论内容 | 评论原文，带表情 |
| 点赞、回复 | 这条评论的点赞数，和它下面的回复条数 |
| 评论 ID | 用来接着取这条评论下的回复 |

## 导出这个视频的全部评论和楼中楼回复

在控制台按页导出，每页 $0.003（约 20 条），楼中楼回复每页 $0.003。开始前会显示预计费用，还能设花费上限；注册送 $0.10，不用绑卡。

| 导出条数 | 页数 | 费用 |
| --- | --- | --- |
| 100 | 约 5 页 | $0.015 |
| 500 | 约 25 页 | $0.075 |
| 1,000 | 约 50 页 | $0.15 |
| 5,000 | 约 250 页 | $0.75 |

## 相关接口和工具

- [快手作品评论](https://feedmcp.com/zh/apis/kuaishou/videos/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.003/页）
- [快手评论的回复](https://feedmcp.com/zh/apis/kuaishou/videos/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.003/页）
- [快手账号的作品列表](https://feedmcp.com/zh/apis/kuaishou/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.03/页）
- [快手热榜和 90 天历史（免费）](https://feedmcp.com/zh/tools/hot-search/kuaishou/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
- [全部在线工具](https://feedmcp.com/zh/tools/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)

## 常见问题

### 快手视频的评论怎么导出成 Excel？

把视频的分享链接贴到上面的输入框，点「免费导出」，再点「下载 Excel」。免费的是前 20 条；要全部评论，登录后在控制台选好条数再导，每页 $0.003。

### 导出 1,000 条快手评论要多少钱？

大约 50 页，$0.15。每页 $0.003，约 20 条；楼中楼回复另按每页 $0.003 算。失败不收费，没有月费。

### 需要快手账号吗？会不会影响我的账号？

不需要，也不会碰到你的账号。你只贴一个链接，不用登录、不用给 Cookie，只能取公开作品下的公开评论。

### 能批量导出一个快手号所有视频的评论吗？

可以用 API 或 MCP 来做：先取这个号的作品列表拿到作品 ID，再逐条取评论。控制台的网页导出一次处理一个视频。

---

网页版: https://feedmcp.com/zh/tools/kuaishou-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools

---

> 在线文档：[https://feedmcp.com/zh/tools/kuaishou-comment-export/](https://feedmcp.com/zh/tools/kuaishou-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
