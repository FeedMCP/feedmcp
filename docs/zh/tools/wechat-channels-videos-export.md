---
title: "视频号作品导出（免费）：导出一个视频号的全部视频和点赞数据 | FeedMCP"
description: "粘贴一个视频号任意一条视频的分享链接，免费导出这个号最近 15 条作品：发布时间、文案、点赞、评论、转发、收藏和时长，存成 Excel、CSV 或 Markdown，不用登录微信。登录后可以导出全部作品，每页 $0.03（约 15 条），失败不收费。"
canonical: "https://feedmcp.com/zh/tools/wechat-channels-videos-export/"
---
# 视频号作品导出（免费）

粘贴一个视频号任意一条视频的分享链接，免费导出这个号最近 15 条作品：发布时间、文案、点赞、评论、转发、收藏和时长，存成 Excel、CSV 或 Markdown，不用登录微信。登录后可以导出全部作品，每页 $0.03（约 15 条），失败不收费。

免费部分：最近 15 条作品。每个网络每天免费 3 次，24 小时内查过的不计次数。

## 能用来做什么

- **看竞品视频号怎么做内容**：哪些选题点赞和转发最高，多久更新一次
- **挑合作达人**：看最近几十条作品的平均互动，不只看爆的那一条
- **整理自己的历史作品**：一次把全部文案和数据存成表格

## 链接在哪里复制

在微信里打开这个号的任意一条视频，点分享，选「复制链接」，把 https://weixin.qq.com/sph/ 开头的链接贴进来，工具会找到它的作者。已经有视频号 ID（v2_ 开头、@finder 结尾）的话直接填 ID。

## 导出的表里有哪些列

| 列名 | 是什么 |
| --- | --- |
| 发布时间 | 中文页面是北京时间 |
| 标题和文案 | 视频的描述文字和话题 |
| 点赞、评论 | 视频号页面上显示的数 |
| 分享、收藏 | 转发给朋友或朋友圈的次数，和收藏数 |
| 时长（秒） | 视频长度 |
| 作品 ID | 填到视频号评论导出里，就能取这条视频的评论 |

## 导出这个视频号的全部作品

在控制台按页导出，每页 $0.03（约 15 条），从新到旧。开始前会显示预计费用，还能设花费上限；注册送 $0.10，不用绑卡。

| 导出条数 | 页数 | 费用 |
| --- | --- | --- |
| 50 | 约 4 页 | $0.12 |
| 100 | 约 7 页 | $0.21 |
| 300 | 约 20 页 | $0.60 |
| 1,000 | 约 67 页 | $2.01 |

## 相关接口和工具

- [视频号账号的作品](https://feedmcp.com/zh/apis/wechat_channels/users/videos/list/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.03/页）
- [视频号作品详情](https://feedmcp.com/zh/apis/wechat_channels/videos/get/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.03/页）
- [按名字搜公众号和视频号](https://feedmcp.com/zh/apis/wechat/accounts/search/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)（$0.03/页）
- [视频号评论导出](https://feedmcp.com/zh/tools/wechat-channels-comment-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
- [公众号文章阅读数查询](https://feedmcp.com/zh/tools/wechat-article-reads/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
- [全部在线工具](https://feedmcp.com/zh/tools/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)

## 常见问题

### 怎么导出一个视频号的全部作品数据？

贴这个号任意一条视频的分享链接，先免费看最近 15 条。要全部作品就登录，在控制台选条数或「全部」，每页 $0.03，约 15 条。

### 能看到播放量吗？

视频号不公开播放量，所以表里没有这一列。比较作品可以看点赞、转发和收藏，转发数最能反映有没有传播开。

### 导出 300 条作品要多少钱？

大约 20 页，$0.60。失败不收费，没有月费，余额一直有效。

### 只知道视频号的名字，没有链接怎么办？

用「微信账号搜索」接口按名字查，type 选 channels，会返回视频号 ID，再填到这里。这个接口每次 $0.03。

---

网页版: https://feedmcp.com/zh/tools/wechat-channels-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools

---

> 在线文档：[https://feedmcp.com/zh/tools/wechat-channels-videos-export/](https://feedmcp.com/zh/tools/wechat-channels-videos-export/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools) · [免费获取 API Key（送 $0.10，免绑卡）](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-tools)
