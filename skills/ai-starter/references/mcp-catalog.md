# MCP 服务分类和用途

## MCP 是什么

MCP（Model Context Protocol）是一种让 AI 智能体安全访问外部工具和数据源的协议。通过 MCP，智能体可以调用文件系统、数据库、API 等外部资源。

## 现有 MCP 服务分类

### 文件操作类

| MCP 服务 | 用途 | 隐私敏感性 |
|----------|------|------------|
| `filesystem` | 读写本地文件 | 中（取决于文件内容） |
| `read_file` | 读取文件内容 | 低 |
| `write_file` | 写入文件内容 | 高（可能破坏文件） |

### 办公工具类

| MCP 服务 | 用途 | 隐私敏感性 |
|----------|------|------------|
| `tencent-docs` | 腾讯文档读写 | 高（企业文档） |
| `tencent-ima` | 知识库访问 | 高（企业知识） |
| `email` | 邮件收发 | 高（通信内容） |

### 浏览器操作类

| MCP 服务 | 用途 | 隐私敏感性 |
|----------|------|------------|
| `browser` | 网页浏览、表单填写 | 中（访问第三方网站） |
| `web-fetch` | 网页内容抓取 | 低 |
| `playwright` | 浏览器自动化 | 中 |

### 数据库类

| MCP 服务 | 用途 | 隐私敏感性 |
|----------|------|------------|
| `mysql` | 关系型数据库操作 | 极高 |
| `postgresql` | 关系型数据库操作 | 极高 |
| `mongodb` | 文档数据库操作 | 极高 |

## 推荐规则

### 按场景匹配

```
内容创作 + 文件管理 → filesystem + read_file
腾讯文档办公 → tencent-docs + tencent-ima
网页数据采集 → web-fetch + browser
浏览器自动化 → playwright
API 集成 → http-request + 特定服务
```

### 按隐私要求

```
无限制 → 所有 MCP 均可
中等限制 → 避免直接连接数据库，可使用 API 层
严格限制 → 仅文件系统 + 腾讯文档（私有部署版本）
```

## MCP 组合示例

### 日常办公场景

```
filesystem（文件读写）
+ tencent-docs（腾讯文档）
+ tencent-ima（知识库）
+ email（邮件处理）
```

### 数据采集场景

```
web-fetch（网页抓取）
+ browser（动态页面）
+ xlsx（数据存储）
```

### 开发者场景

```
filesystem（代码读写）
+ github（代码管理）
+ http-request（API 测试）
```

> ⚠️ MCP 服务需在 WorkBuddy 中实际配置后方可使用，具体服务名称以 `~/.workbuddy/mcp.json` 配置为准。
