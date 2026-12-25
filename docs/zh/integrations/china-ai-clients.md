---
title: "国产 AI 客户端 MCP 兼容清单：豆包工作、千问办公、扣子、Trae、CodeBuddy、通义灵码、Dify | FeedMCP"
description: "FeedMCP 远程 MCP 在豆包工作、千问办公、扣子、Trae、CodeBuddy、通义灵码、Cherry Studio、Dify 里的接入方式、配置入口和登录方式对照，配置按各家官方文档核对。"
canonical: "https://feedmcp.com/zh/integrations/china-ai-clients/"
---
[客户端接入](../integrations.md) / 国产 AI 客户端兼容清单


# 国产 AI 客户端接入小红书、抖音、公众号 MCP 兼容清单

豆包工作、千问办公、扣子、Trae、CodeBuddy、WorkBuddy、Cherry Studio、Dify、通义灵码都能接 FeedMCP 的远程 MCP（`https://api.feedmcp.com/mcp`），接好后用中文让 AI 读小红书、抖音、公众号、B 站、知乎、微博等 21 个平台的公开数据。下表的配置入口按各家官方文档核对（2026 年 12 月）。

| 客户端 | 怎么接 | 登录方式 | 配置入口 | 教程 |
| --- | --- | --- | --- | --- |
| 豆包工作 | 自定义连接器（HTTP） | OAuth，不用 Key | 插件或连接器 → 添加 → 新建自定义连接器 | [专页教程](https://feedmcp.com/zh/integrations/doubao/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) |
| 千问办公（QwenWork） | 连接器（Streamable HTTP） | API Key（请求头） | 扩展 → 连接器 → + 添加 | [本页下文](#千问办公-qwenwork) |
| 扣子（现 TRAE 轻量版） | MCP 插件，或环境变量 + REST API | API Key（Header 列表） | 资源库 → + 资源 → 插件 | [专页教程](https://feedmcp.com/zh/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) |
| Trae | 远程 MCP | API Key（请求头） | 设置 → MCP → 添加 → 手动添加 | [本页下文](#trae) |
| CodeBuddy IDE（WorkBuddy Code） | 远程 MCP（streamableHttp） | API Key（请求头） | `~/.codebuddy/mcp.json` | [本页下文](#codebuddy-ide-workbuddy-code) |
| WorkBuddy | 远程 MCP（Streamable HTTP） | API Key（请求头） | MCP / 工具配置 → 自定义远程 MCP | [专页教程](https://feedmcp.com/zh/integrations/workbuddy/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) |
| Cherry Studio | 远程 MCP（Streamable HTTP） | API Key（请求头） | 设置 → MCP 服务器 → 添加服务器 | [专页教程](https://feedmcp.com/zh/integrations/cherry-studio/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) |
| Dify | MCP 工具（HTTP） | OAuth，或 API Key（自定义请求头） | 集成 → 工具 → MCP | [本页下文](#dify) |
| 通义灵码（Qoder CN） | STDIO，用 mcp-remote 转接 | API Key | 个人设置 → MCP 服务 → + | [本页下文](#通义灵码-qoder-cn) |
| 通义千问（Qwen-Agent / 百炼） | 远程 MCP，或百炼导入 OpenAPI | API Key | Qwen-Agent 配置 / 百炼自定义工具 | [专页教程](https://feedmcp.com/zh/integrations/qwen/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) |
| DeepSeek | 经 Cherry Studio 等客户端，或 API Function Calling | API Key | 客户端里同时启用 DeepSeek 模型和 FeedMCP | [专页教程](https://feedmcp.com/zh/integrations/deepseek/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations) |

## 通用填法

客户端只要能添加 Streamable HTTP 类型的远程 MCP，就按下表填：

| 配置项 | 填写值 |
| --- | --- |
| 服务器名称 | `feedmcp` |
| 传输协议 | Streamable HTTP（配置文件里可能写作 `streamable-http` 或 `streamableHttp`） |
| 服务端地址（URL） | `https://api.feedmcp.com/mcp` |
| 请求头（Header） | `Authorization: Bearer fmk_live_你的Key` |

Key 在[控制台](https://feedmcp.com/zh/console/keys/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)创建，邮箱注册送 $0.10 试用额度，不用绑卡。建议每个客户端单独建一把 Key，并设好花费上限。

## Trae

打开 **设置 → MCP → 添加 → 手动添加**，粘贴下面的 JSON 并确认。只在某个项目里用的话，先在 **设置 → MCP** 打开「项目级 MCP」开关，再把 JSON 写进项目根目录的 `.trae/mcp.json`，并把这个文件加进 `.gitignore`。

```json
{
  "mcpServers": {
    "feedmcp": {
      "url": "https://api.feedmcp.com/mcp",
      "headers": {
        "Authorization": "Bearer fmk_live_你的Key"
      }
    }
  }
}
```

官方说明：[Trae 添加 MCP Server](https://docs.trae.cn/ide_add-mcp-servers)

## CodeBuddy IDE（WorkBuddy Code）

在对话面板右上角点齿轮进入 **MCP** 页，或点输入框左下角 **+ → MCP → 配置 MCP**，编辑用户级的 `~/.codebuddy/mcp.json`（Windows 为 `%USERPROFILE%\.codebuddy\mcp.json`）：

```json
{
  "mcpServers": {
    "feedmcp": {
      "type": "streamableHttp",
      "url": "https://api.feedmcp.com/mcp",
      "headers": {
        "Authorization": "Bearer fmk_live_你的Key"
      }
    }
  }
}
```

`headers` 里的值不会展开环境变量，Key 要直接写进去。保存后回到「我的 MCP」查看连接状态。官方说明：[CodeBuddy MCP](https://www.codebuddy.cn/docs/ide/User-guide/MCP)

## 千问办公（QwenWork）

在左侧导航进入 **扩展 → 连接器**，点右上角 **+ 添加**：

- **粘贴 JSON 配置**：粘贴下面的 JSON 后点「导入」。
- **手动填写配置**：服务器类型选 Streamable HTTP，服务器地址填 `https://api.feedmcp.com/mcp`，Headers 添加 `Authorization: Bearer fmk_live_你的Key`。

```json
{
  "mcpServers": {
    "feedmcp": {
      "type": "streamable-http",
      "url": "https://api.feedmcp.com/mcp",
      "headers": {
        "Authorization": "Bearer fmk_live_你的Key"
      }
    }
  }
}
```

添加后要**新建一个对话任务**，新连接器才会生效。官方说明：[千问办公连接器](https://help.aliyun.com/zh/qwenwork/qw-connectors)

## Dify

进入 **集成 → 工具 → MCP**，添加 MCP 服务器：服务器 URL 填 `https://api.feedmcp.com/mcp`，再填名称和服务器标识符（比如 `feedmcp`）。鉴权二选一：

- **OAuth，不用 Key**：保持「动态客户端注册」开启，按提示授权，在 FeedMCP 登录页用邮箱验证码登录后点「允许」。
- **API Key**：在高级选项的自定义请求头里加 `Authorization: Bearer fmk_live_你的Key`。

添加后，在工作流的工具节点或 Agent 节点里选 FeedMCP 的工具。用 HTTP 请求节点或导入 OpenAPI 的做法见 [Dify 与 n8n 专页](https://feedmcp.com/zh/integrations/dify-n8n/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)。官方说明：[Dify 连接 MCP 服务器](https://docs.dify.ai/zh/cloud/use-dify/workspace/tools)

## 通义灵码（Qoder CN）

通义灵码插件的 MCP 设置有 STDIO 和 SSE 两种类型。FeedMCP 用的是 Streamable HTTP，可以选 STDIO，用 `mcp-remote` 转接（本机需要装 Node.js）：在右上角头像进入 **个人设置 → MCP 服务**，点 **+**，用配置文件添加下面的 JSON。MCP 工具要在**智能体模式**下使用。

```json
{
  "mcpServers": {
    "feedmcp": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://api.feedmcp.com/mcp",
        "--header",
        "Authorization: Bearer fmk_live_你的Key"
      ]
    }
  }
}
```

官方说明：[通义灵码 MCP](https://help.aliyun.com/zh/lingma/guide-for-using-mcp)

## 接好后怎么验证

新开一个对话，说「用 FeedMCP 的 find 工具查一下抖音热榜接口」。能返回 `douyin.trends.list` 和单价 $0.003 就说明接通了，这一步免费。

## 中国大陆网络

FeedMCP 走标准 HTTPS（443 端口），各平台数据都在云端获取，不需要本机爬虫、社媒账号或代理池。配置前可以先运行下面的命令看网络是否通，免费、不用 Key：

```bash
curl -i https://api.feedmcp.com/v1/catalog/status
```

## 常见问题

### 哪些国产客户端可以不填 Key 接入 FeedMCP？

豆包工作的自定义连接器和 Dify 的 MCP 工具支持 OAuth：填好地址后，在浏览器里登录 FeedMCP 并点「允许」，不用复制 Key。其他客户端在请求头里填 `Authorization: Bearer fmk_live_…`。

### 客户端只能添加 STDIO 类型的 MCP 怎么办？

用 `mcp-remote` 把远程地址转成本地进程，写法见上面的[通义灵码（Qoder CN）](#通义灵码-qoder-cn)配置；本机需要装 Node.js。

### 扣子还能接 FeedMCP 吗？

能。能使用资源库的账号用「基于 MCP 服务创建插件」接成插件；在 TRAE 编程轻量版里把 Key 存成环境变量，让 AI 写代码调用 REST API。步骤见[扣子专页](https://feedmcp.com/zh/integrations/coze/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)。

### 在国产客户端里用 FeedMCP 要多少钱？

按次付费、没有月费，每次 $0.0005 起（大多数平台 $0.003/次，小红书和微信 $0.03/次），失败调用不收费。邮箱注册送 $0.10 试用额度，在线充值 $10 起，支持微信支付和支付宝。

## 更多接入方式

- [全部客户端接入教程](https://feedmcp.com/zh/integrations/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)
- [Postman / Apifox 导入 OpenAPI](https://feedmcp.com/zh/integrations/postman-apifox/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations)：先在接口调试工具里试，再写代码

---

网页版: https://feedmcp.com/zh/integrations/china-ai-clients/?utm_source=github-docs&utm_medium=docs&utm_campaign=zh-integrations
