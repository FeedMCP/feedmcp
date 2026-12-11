---
title: "快速开始 | FeedMCP 文档"
description: "三步拿到第一份数据：注册拿 Key、调用接口、接进 AI。"
canonical: "https://feedmcp.com/zh/docs/quickstart/"
---
[文档](../docs.md)


# 快速开始

## 1. 拿 Key

到[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)用邮箱注册，送 $0.10 试用额度，然后建一把 API Key。Key 只显示一次，请马上保存，放进环境变量：

```bash
export FEEDMCP_API_KEY="fmk_live_…"
```

## 2. 第一次调用

取抖音热榜（HTTP cURL）：

```bash
curl "https://api.feedmcp.com/v1/douyin/trends/list" \
  -H "Authorization: Bearer $FEEDMCP_API_KEY"
```

或者直接用零依赖官方 Python SDK（`pip install feedmcp-sdk`，[PyPI](https://pypi.org/project/feedmcp-sdk/)）：

```python
from feedmcp import FeedMCPClient

client = FeedMCPClient()  # 读取环境变量 FEEDMCP_API_KEY
res = client.call("douyin.trends.list", max_price="0.002")
print(res["data"]["items"][:5])
```

返回里 `data.items` 是热榜条目，`meta.billing` 写着这次扣了多少、还剩多少。也可以在 [Apifox 中文在线文档](https://feedmcp.apifox.cn) 中直接可视化试调全部 193 个端点。

## 3. 接进 AI

装好 MCP 后直接用自然语言要数据，见 [MCP 服务](https://feedmcp.com/zh/mcp/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)。

```bash
claude mcp add --transport http feedmcp https://api.feedmcp.com/mcp --header "Authorization: Bearer $FEEDMCP_API_KEY"
```

## 接下来

- 找接口：[全部接口](https://feedmcp.com/zh/apis/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)，或者免费调用 `GET https://api.feedmcp.com/v1/catalog/search?q=小红书评论`
- 弄清楚收费：[计费](https://feedmcp.com/zh/docs/billing/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)
- 处理错误：[错误码](https://feedmcp.com/zh/docs/errors/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs)

---

网页版: https://feedmcp.com/zh/docs/quickstart/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-docs
