# IDE 能力矩阵

> 本文件覆盖国内外主流 AI 编程 IDE，重点补充国内厂商产品。
> 数据来源：2026年4月多方搜索验证

---

## 一、国内厂商 IDE 全家桶

### 1. 腾讯系

| 产品 | 全称 | 定位 | AI 能力 | 本地模型 | 上手难度 | 推荐场景 |
|------|------|------|---------|---------|---------|---------|
| **CodeBuddy** | 腾讯云代码助手（Tencent Cloud CodeBuddy） | AI 编程助手 | ⭐⭐⭐⭐ | ❌（云端） | 低 | 日常编程提效，深度集成腾讯云生态 |
| **Cloud Studio** | 腾讯云 Cloud Studio | 云端 IDE | ⭐⭐⭐ | ❌ | 低 | 不想装本地环境、快速上手 |
| **Craft 智能体** | CodeBuddy 内置 | Agent 级代码生成 | ⭐⭐⭐⭐⭐ | ❌ | 中 | 中大型项目复杂工程开发 |

> **接入方式**：CodeBuddy 插件登录腾讯云账号，自动识别云函数/SCF、云数据库等资源，支持 MCP 协议。

---

### 2. 阿里系

| 产品 | 全称 | 定位 | AI 能力 | 本地模型 | 上手难度 | 推荐场景 |
|------|------|------|---------|---------|---------|---------|
| **通义灵码** | Tongyi Lingma | AI 编程助手 | ⭐⭐⭐⭐⭐ | ✅（通义千问 API） | 低 | 前端/Java/Python，日常编程提效 |
| **通义千问 API** | DashScope | 模型 API 市场 | - | ✅ | 低 | 接入阿里系模型（qwen-plus 等） |
| **百炼平台** | 阿里云百炼 | 模型服务 | - | ✅ | 中 | 需要阿里系模型的开发场景 |

> **接入方式**：
> ```bash
> # 百炼 API 调用示例（Python）
> from openai import OpenAI
> client = OpenAI(
>     api_key="your-api-key",
>     base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
> )
> response = client.chat.completions.create(
>     model="qwen-plus",
>     messages=[{"role": "user", "content": "写一个 Vue 组件"}]
> )
> ```

---

### 3. 字节系

| 产品 | 全称 | 定位 | AI 能力 | 本地模型 | 上手难度 | 推荐场景 |
|------|------|------|---------|---------|---------|---------|
| **豆包 MarsCode** | Doubao MarsCode | AI 编程助手 | ⭐⭐⭐⭐ | ❌ | 低 | 前端开发者日常编码辅助 |
| **TRAE** | TRAE（字节原生 AI IDE） | 原生 AI IDE | ⭐⭐⭐⭐⭐ | 部分 | 中 | 深度 AI 编程，中文开发者优化，集成豆包大模型 |
| **扣子** | Coze（coze.cn） | AI Bot 开发平台 | ⭐⭐⭐⭐ | ❌ | 极低 | 不想写代码，快速搭对话 Bot/工作流 |

> **扣子定位说明**：扣子是 Bot 编排平台，不是传统 IDE，但它是字节系最重要的 AI 应用工具，适合非技术用户快速出成果。
>
> **接入方式**：
> ```bash
> # 火山引擎（豆包模型 API）
> curl -X POST https://ark.cn-beijing.volces.com/api/v3/chat/completions \
>   -H "Authorization: Bearer $ARK_API_KEY" \
>   -H "Content-Type: application/json" \
>   -d '{"model": "doubao-pro-32k", "messages": [{"role": "user", "content": "Hello"}]}'
> ```

---

### 4. 百度系

| 产品 | 全称 | 定位 | AI 能力 | 本地模型 | 上手难度 | 推荐场景 |
|------|------|------|---------|---------|---------|---------|
| **文心快码** | Baidu Comate | AI 编程助手 | ⭐⭐⭐⭐ | ❌ | 低 | Java/Go/Python 开发，深度集成百度云 |

---

## 二、国际主流 IDE（国内可用）

| IDE | 定位 | AI 能力 | 本地模型 | 上手难度 |
|-----|------|---------|---------|---------|
| **Cursor** | AI First 编辑器 | ⭐⭐⭐⭐⭐ | ✅（Ollama/LM Studio） | 低 |
| **VS Code + Copilot** | 通用编辑器 + AI | ⭐⭐⭐⭐ | ✅（Copilot 自有模型） | 中 |
| **Windsurf** | Agent 优先编辑器 | ⭐⭐⭐⭐ | ✅ | 低 |
| **JetBrains AI Assistant** | JetBrains 全家桶 AI | ⭐⭐⭐⭐ | 部分 | 低 |

---

## 三、IDE 推荐规则

### 按用户类型

```
完全不懂代码 → 扣子（Coze）/ WorkBuddy
懂一点代码   → 通义灵码 / 豆包 MarsCode / 扣子
能写代码     → 通义灵码 / Cursor / CodeBuddy
深度开发者   → Cursor + Ollama / TRAE / CodeBuddy
完全不想装环境 → Cloud Studio / 扣子
本地数据不上云 → Cursor + Ollama
```

### 按前端框架偏好（必须追问）

```
Vue 开发者   → 通义灵码 + VS Code（Volar 插件）/ Cursor
React 开发者 → 通义灵码 + Cursor / VS Code（ESLint+Prettier）
两者都会     → 按当前项目技术栈判断
Angular 开发者 → 通义灵码 / Cursor
```

### IDE 决策树

```
START: 用户类型？
├─ 完全不懂代码
│   └─ 想快速出结果 → 扣子（Coze）/ WorkBuddy
├─ 前端开发者
│   ├─ Vue 技术栈 → 通义灵码 + VS Code(Volar) / Cursor
│   └─ React 技术栈 → 通义灵码 + Cursor / VS Code(ESLint+Prettier)
├─ 全栈开发者
│   └─ 有云服务需求 → CodeBuddy / 通义灵码
└─ 想深入 Agent 开发
    └─ → Cursor + Ollama / TRAE
```

---

## 四、国内 IDE 能力对比速查

| IDE | 代码补全 | Agent 模式 | 本地模型 | 腾讯云集成 | 阿里云集成 | CLI 工具 |
|-----|---------|-----------|---------|-----------|-----------|---------|
| CodeBuddy（腾讯） | ✅✅✅ | ✅（Craft） | ❌ | ✅✅✅ | ❌ | ✅ |
| 通义灵码（阿里） | ✅✅✅✅ | ✅（基础） | ✅ | ❌ | ✅✅✅ | ✅ |
| 豆包 MarsCode（字节） | ✅✅✅ | ✅（基础） | ❌ | ❌ | ❌ | ✅ |
| TRAE（字节） | ✅✅✅✅ | ✅✅✅ | 部分 | ❌ | ❌ | ✅ |
| 扣子 Coze（字节） | ❌ | ✅✅✅✅ | ❌ | ❌ | ❌ | ❌ |
| Cursor | ✅✅✅✅ | ✅✅✅ | ✅ | ❌ | ❌ | ✅✅✅ |
| Cloud Studio（腾讯） | ✅✅ | ✅（基础） | ❌ | ✅ | ❌ | ❌ |

---

## 五、下一步追问设计

```
前端开发场景：
  → 追问1：你主要用 Vue 还是 React？（或 Angular？）
  → 追问2：你现在用的是什么 IDE？（VS Code/通义灵码/Cursor/其他）
  → 追问3：需不需要接腾讯云或阿里云资源？

非前端开发场景：
  → 追问1：主要用什么语言？（Python/Java/Go/Node.js）
  → 追问2：需不需要连云服务？（腾讯云/阿里云/自建/不需要）
  → 追问3：有没有本地部署要求？（不上云/可以上云/无所谓）
```
