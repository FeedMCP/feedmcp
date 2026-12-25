---
title: "微博评论导出（免费）：贴微博链接导出评论到 Excel / CSV | FeedMCP"
description: "粘贴一条微博的链接，不用登录微博就能免费导出前 20 条评论：内容、时间、评论者、点赞和回复数，存成 Excel、CSV 或 Markdown。登录后可以导出全部评论和楼中楼回复，每页 $0.003（约 20 条），失败不收费。"
canonical: "https://feedmcp.com/zh/tools/weibo-comment-export/"
---
# 微博评论导出（免费）

粘贴一条微博的链接，不用登录微博就能免费导出前 20 条评论：内容、时间、评论者、点赞和回复数，存成 Excel、CSV 或 Markdown。登录后可以导出全部评论和楼中楼回复，每页 $0.003（约 20 条），失败不收费。

免费部分：前 20 条评论。每个网络每天免费 3 次，24 小时内查过的不计次数。

## 能用来做什么

- **看一条热门微博下面在说什么**：按点赞排序，最前面的几十条基本就是主流看法
- **品牌微博和活动复盘**：把评论存成表格，分成好评、提问和投诉三类
- **写论文、做舆情研究**：拿到带时间和点赞数的原始评论，登录导出时可以去掉昵称和用户 ID

## 链接在哪里复制

电脑上点一下微博的发布时间，会打开这条微博的单独页面，复制地址栏里的链接就行；手机上点微博右上角的菜单，选「复制链接」。weibo.com 和 m.weibo.cn 的链接、纯数字的微博 ID 都能认。

## 导出的表里有哪些列

| 列名 | 是什么 |
| --- | --- |
| 评论时间 | 中文页面是北京时间 |
| 评论者 | 微博昵称 |
| 评论内容 | 评论原文，带表情 |
| 点赞、回复 | 这条评论的点赞数，和它下面的回复条数 |
| 评论 ID | 用来接着取这条评论下的回复 |

## 导出这条微博的全部评论和楼中楼回复

在控制台按页导出，每页 $0.003（约 20 条），楼中楼回复每页 $0.003。开始前会显示预计费用，还能设花费上限；注册送 $0.10，不用绑卡。

| 导出条数 | 页数 | 费用 |
| --- | --- | --- |
| 100 | 约 5 页 | $0.015 |
| 500 | 约 25 页 | $0.075 |
| 1,000 | 约 50 页 | $0.15 |
| 5,000 | 约 250 页 | $0.75 |

## 相关接口和工具

- [微博评论列表](https://feedmcp.com/zh/apis/weibo/posts/comments/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.003/页）
- [微博评论的回复](https://feedmcp.com/zh/apis/weibo/comments/replies/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.003/页）
- [按关键词搜微博](https://feedmcp.com/zh/apis/weibo/posts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.003/页）
- [微博热搜榜和 90 天历史（免费）](https://feedmcp.com/zh/tools/hot-search/weibo/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
- [全部在线工具](https://feedmcp.com/zh/tools/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)

## 常见问题

### 导出一条微博的 1,000 条评论要多少钱？

大约 50 页，$0.15。评论列表每页 $0.003，一页约 20 条；要连楼中楼回复一起导，回复另按每页 $0.003 算。失败不收费，没有月费。

### 需要微博账号或者 Cookie 吗？

不需要。网页上直接贴链接就能用，不装插件，也不用交 Cookie。只能取公开微博下的公开评论。

### 为什么导出的条数比微博上显示的评论数少？

微博显示的评论数把楼中楼回复也算在里面，被删除、折叠和仅好友可见的也可能计入。勾选「包含楼中楼回复」会把回复一起取回来，微博不公开展示的评论取不到。

### 能一次导出很多条微博的评论吗？

控制台一次导一条。要处理一批微博，用 API 或 MCP：先用关键词搜索或博主微博列表拿到微博 ID，再逐条取评论，用的是同一个账号余额。

---

网页版: https://feedmcp.com/zh/tools/weibo-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools

---

> 在线文档：[https://feedmcp.com/zh/tools/weibo-comment-export/](https://feedmcp.com/zh/tools/weibo-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
