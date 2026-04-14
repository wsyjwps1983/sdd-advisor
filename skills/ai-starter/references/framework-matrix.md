# 开发框架复杂度矩阵

> 本文件覆盖 AI 应用开发框架 + SDD 规范驱动工具（用户明确要求聚焦 SDD 工具）
> 数据来源：2026年4月多方搜索核实（GitHub + dacaiai.cn）

---

## 一、AI 应用开发框架（六大主流）

> 来源：大才AI（dacaiai.cn）六大框架对比文章

### 1. Dify — 生产级 LLM 应用平台

| 属性 | 内容 |
|------|------|
| **定位** | 生产级 AI 应用的"瑞士军刀"——融合 BaaS + LLMOps |
| **核心能力** | RAG、可视化工作流、模型管理、API 发布、监控日志、Prompt 工程 |
| **开源** | ✅ 完全开源（GitHub 9.8万+ Stars） |
| **复杂度** | ⭐⭐ |
| **私有化** | ✅ Docker 私有部署（最低 2核4G） |
| **适用人群** | 开发者、企业技术团队 |
| **典型场景** | 智能客服、知识库助手、AI 中台、生产级 AI 应用 |

**选型一句话**：想做生产级 AI 应用但不想从零搭基础设施，选 Dify。

**学习路径**：
```
第1步（入门）：Dify 概述 + Docker 一键部署，跑通第一个 LLM 应用
  → 预计：1-2 天

第2步（进阶）：RAG 知识库配置 + 可视化工作流编排
  → 预计：3-5 天

第3步（实战）：API 发布 + LLMOps 监控，接入真实业务数据
  → 预计：1-2 周
```

---

### 2. Coze（扣子）— 零代码智能体平台

| 属性 | 内容 |
|------|------|
| **定位** | 零代码智能体"乐高工厂"——字节跳动出品，拖拽+配置即搭建 AI Bot |
| **核心能力** | Bot 编排、知识库、工作流、上千插件、一键发布 |
| **开源** | ❌ 闭源（coze.cn）；2025年已发布开源版 |
| **复杂度** | ⭐（极低，5分钟上线） |
| **上下文限制** | 国内版 6000 Token |
| **适用人群** | 产品经理、运营、内容创作者、无技术背景者 |
| **典型场景** | 客服机器人、内容助手、社群 Bot |

**选型一句话**：不想写代码，想快速出 Bot 原型，选 Coze。

**学习路径**：
```
第1步（入门）：5 分钟创建第一个 Bot
  → 预计：30 分钟

第2步（进阶）：工作流编排 + 知识库 RAG
  → 预计：2-3 天

第3步（实战）：插件开发 + 多 Bot 协作
  → 预计：1 周

第4步（发布）：一键发布到多平台
  → 预计：1 天
```

---

### 3. AutoGen — 多智能体协作框架

| 属性 | 内容 |
|------|------|
| **定位** | 多智能体"对话式协作"框架——微软出品 |
| **核心能力** | 多 Agent 自动对话与任务分解、自定义角色/行为/工具 |
| **开源** | ✅ 完全开源（微软） |
| **复杂度** | ⭐⭐⭐⭐ |
| **适用人群** | AI 研究者、高级开发者 |
| **典型场景** | 自动化代码生成、复杂决策、多 Agent 协作研究 |

**选型一句话**：想研究多 Agent 协作、任务分解，做前沿探索，选 AutoGen。

**学习路径**：
```
第1步：创建两个 Agent 对话，跑通第一个任务
  → 预计：2-3 天

第2步：多 Agent 协作 + 工具调用，实现"代码审查团队"
  → 预计：1 周

第3步：复杂任务分解 + 生产监控
  → 预计：2-3 周
```

---

### 4. LangChain — LLM 开发框架

| 属性 | 内容 |
|------|------|
| **定位** | LLM 开发的"乐高积木"——最流行的 LLM 应用开发框架 |
| **核心能力** | RAG、Agent、Chain、Memory、工具调用；与 OpenAI/Anthropic/HuggingFace 深度集成 |
| **开源** | ✅ 完全开源（GitHub 100万+ Stars） |
| **复杂度** | ⭐⭐⭐⭐ |
| **适用人群** | 喜欢深度定制的开发者、技术极客 |
| **典型场景** | 从零构建复杂 AI 系统、深度 RAG、定制 Agent 逻辑 |

**选型一句话**：想深度定制、玩转 RAG 和 Agent，追求技术灵活性，选 LangChain。

**学习路径**：
```
第1步：LangChain 概述 + LCEL 链式调用，创建第一个 Chain
  → 预计：3-5 天

第2步：RAG 实现 + Agent 开发，构建知识库问答系统
  → 预计：1-2 周

第3步：LangServe 生产部署 + 监控
  → 预计：2-3 周
```

---

### 5. CrewAI — 多角色智能体框架

| 属性 | 内容 |
|------|------|
| **定位** | 多角色智能体"项目管理团队"——AI 像人类团队一样分工协作 |
| **核心能力** | 清晰角色分工（项目经理/研究员/撰稿人/审核员）、语法简洁 |
| **开源** | ✅ 完全开源 |
| **复杂度** | ⭐⭐⭐ |
| **适用人群** | 企业自动化团队、需要复杂流程管理的开发者 |
| **典型场景** | 自动化内容生产、市场分析、报告生成 |

**选型一句话**：想用 AI 团队自动写报告、做调研，CrewAI 角色分工最清晰。

**学习路径**：
```
第1步：创建第一个 Crew（研究 + 撰写双 Agent），跑通报告生成
  → 预计：2-3 天

第2步：多角色协作 + 工具集成，创建"市场调研团队"
  → 预计：1 周

第3步：知识库接入 + 生产部署
  → 预计：2 周
```

---

## 二、SDD 规范驱动工具（核心区）

> AI 编程的第三类工具——不是开发框架，是"让 AI 按规范写代码"的方法论工具。
> **六工具合计 230K+ GitHub Stars**，正在成为 AI 编程的标准配置。

### 选型总览

| 工具 | Stars | 解决什么问题 | 复杂度 | 一句话定位 |
|------|-------|-------------|--------|-----------|
| **Gstack** | ~69.6K ⭐ | 虚拟工程团队 | ⭐⭐⭐⭐ | YC CEO 开源的 23 角色流水线 |
| **Superpowers** | ~61K ⭐ | 怎么写 | ⭐⭐⭐⭐ | 强制 TDD + 完整工程方法论 |
| **ECC** | ~49.9K ⭐ | Agent 编排 | ⭐⭐⭐ | Anthropic 黑客松冠军的 13 Agent 套件 |
| **OpenSpec** | ~26.8K ⭐ | 写什么 | ⭐ | 轻量规范对齐，工具无关 |
| **GSD** | ~23.1K ⭐ | 持续写好 | ⭐⭐ | 上下文不腐烂，子代理隔离 |
| **Spec-Kit** | 官方出品 | 全流程规范 | ⭐⭐⭐ | GitHub 官方的 SDD 工程化工具包 |

---

### 1. Superpowers — 强制 TDD + 完整工程方法论

| 属性 | 内容 |
|------|------|
| **定位** | AI 编程代理的完整开发方法论，强制 TDD，深度集成 Claude Code |
| **解决的问题** | "AI 写代码不规范"——强制测试先行，不合格代码会被删除 |
| **Stars** | ~61K ⭐ |
| **技术栈** | Shell 76.4% + JS/Python |
| **核心差异** | 唯一真正强制 TDD 的工具——会删除测试之前写好的代码 |
| **适用人群** | Claude Code 重度用户、信奉 TDD、追求代码质量 |

**GitHub**：github.com/simulator/superpowers

**选型一句话**：深度用 Claude Code + 信奉 TDD，选 Superpowers。

**学习路径**：
```
第1步（入门）：安装 + Claude Code 绑定，跑通 TDD 闭环
  → 预计：1-2 天

第2步（进阶）：核心流程（头脑风暴 → Git Worktree → 微任务 → TDD → 审查）
  → 预计：1 周

第3步（实战）：技能组合 + AI 自主运行 2 小时+ 任务
  → 预计：2-3 周
```

---

### 2. Gstack — 虚拟软件工程团队

| 属性 | 内容 |
|------|------|
| **定位** | YC CEO Garry Tan 开源的 AI 软件工厂工具集，将 Claude Code 变成虚拟工程团队 |
| **解决的问题** | "一个人没有团队"——CEO/PM/工程师/QA/SRE/安全官各司其职 |
| **Stars** | ~69.6K ⭐ |
| **角色数量** | 23 个专业化技能，覆盖 8 类工程角色 |
| **核心差异** | 模拟完整创业公司团队结构，可扩展到 10-15 个并行冲刺 |

**GitHub**：github.com/garrytan/gstack

**核心角色**：

| 角色 | 职责 |
|------|------|
| `/office-hours` | 产品顾问，6 个强制问题重新框定产品 |
| `/autoplan` | 一键运行 CEO→设计→工程全流程审查 |
| `/plan-eng-review` | 工程经理锁定架构、数据流、故障模式 |
| `/review` | 资深工程师找 CI 通过但生产爆炸的 bug |
| `/cso` | 首席安全官，OWASP Top 10 + STRIDE 威胁建模 |
| `/qa` | QA 负责人，真实浏览器 + 自动修复 + 回归测试 |
| `/ship` | 发布工程师，同步 main → 运行测试 → 推送 |

**选型一句话**：想让一个人活成一个工程团队，选 Gstack。

**安装**：Claude Code 中粘贴安装命令，30 秒完成。

**学习路径**：
```
第1步（入门）：安装 + 用 /office-hours 重新框定一个产品想法
  → 预计：30 分钟

第2步（进阶）：/autoplan → 实现 → /review → /qa → /ship 跑通完整流程
  → 预计：2-3 天

第3步（实战）：10-15 个并行冲刺，每天产出 1-2 万行代码
  → 预计：1-2 周
```

---

### 3. OpenSpec — 轻量级规范对齐

| 属性 | 内容 |
|------|------|
| **定位** | AI 原生规范驱动开发系统，让 AI 在写代码前先对齐需求 |
| **解决的问题** | "AI 和我理解不一致"——Spec Delta 变更对比文档 |
| **Stars** | ~26.8K ⭐ |
| **技术栈** | TypeScript 98.7%，Node.js |
| **核心差异** | 工具无关，不绑定任何 AI 工具；Spec Delta 生成变更对比文档 |
| **适用人群** | 棕地项目增量开发、多 AI 工具并行、团队代码审查 |

**GitHub**：github.com/open-spec

**选型一句话**：在已有代码库上做 AI 辅助 + 用多种 AI 工具，选 OpenSpec。

**学习路径**：
```
第1步（入门）：OpenSpec 四类文档（proposal → tasks → design → spec delta）
  → 预计：1-2 天

第2步（进阶）：用 Spec Delta 做变更对比，团队协作审查
  → 预计：3-5 天

第3步（实战）：自定义 Schema + 威胁模型等自定义规范
  → 预计：1 周
```

---

### 4. GSD — 上下文不腐烂

| 属性 | 内容 |
|------|------|
| **定位** | 上下文工程系统，解决"长对话质量退化"问题 |
| **解决的问题** | "AI 聊久了质量变差"——子代理隔离 + 实时监控 |
| **Stars** | ~23.1K ⭐ |
| **技术栈** | JavaScript/Node.js |
| **核心差异** | 架构层面解决上下文腐烂，第 50 个任务与第 1 个质量一致 |
| **适用人群** | 上下文腐烂困扰者、多任务并行、vibe coder |

**选型一句话**：长对话质量退化最痛、喜欢简单流程，选 GSD。

**学习路径**：
```
第1步（入门）：子代理隔离机制，安装跑通第一个任务
  → 预计：1-2 天

第2步（进阶）：多任务并行编排，观察上下文隔离效果
  → 预计：3-5 天

第3步（实战）：Codebase Mapping + 上下文监控，在大型项目中验证
  → 预计：1 周
```

---

### 5. Spec-Kit — GitHub 官方 SDD 工程化工具包

| 属性 | 内容 |
|------|------|
| **定位** | GitHub 官方开源 SDD 工程化工具包，"规范→计划→任务→实现"结构化流程 |
| **解决的问题** | "规范写了但 AI 不执行"——将规范转化为可执行工作流 |
| **来源** | github.com/spec-kit |
| **AI 助手支持** | Claude Code / Copilot / Cursor / Gemini CLI / Windsurf / Codex CLI / Qwen Code / Amazon Q |
| **核心差异** | GitHub 官方背书，四阶段工作流端到端自动化 |

**GitHub**：github.com/spec-kit

**四阶段工作流**：
```
第1步 Constitution（宪法）→ 定义架构原则和编码规范
第2步 Specify + Plan（规范与计划）→ spec.md + plan.md
第3步 Tasks（任务分解）→ 可并行任务列表
第4步 Implement（实现）→ 按验收标准执行
```

**选型一句话**：想要 GitHub 官方背书的完整 SDD 流程，选 Spec-Kit。

**安装**：
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git
```

**学习路径**：
```
第1步：specify init 新建项目，建立 constitution.md
  → 预计：1 天

第2步：/speckit.specify → /speckit.plan → /speckit.tasks 完整三阶段
  → 预计：2-3 天

第3步：/speckit.implement + /speckit.analyze 生产验证
  → 预计：1 周
```

---

### 6. Everything-Claude-Code（ECC）— Agent 编排套件

| 属性 | 内容 |
|------|------|
| **定位** | Anthropic 黑客松冠军的开源 Claude Code 增强套件 |
| **解决的问题** | "Claude Code 缺少专业 Agent 编排"——13 个专业 Agent + 40+ Skills |
| **Stars** | ~49.9K ⭐ |
| **作者** | Affaan Mustafa（Anthropic 黑客松冠军） |
| **核心差异** | 13 个专业 Agent 自动协作，AgentShield 安全审计（912 条规则） |

**GitHub**：github.com/affaan-m/everything-claude-code

**13 个专业 Agent**：

| Agent | 职责 | 工具权限 |
|-------|------|---------|
| Planner | 高级任务分解 | 广泛（编排型） |
| Architect | 系统架构决策 | 广泛（编排型） |
| TDD Guide | TDD 流程引导 | 代码+测试工具 |
| Code Reviewer | 通用代码审查 | 只读分析 |
| Security Reviewer | 安全专项审查 | 只读分析 |
| Build Error Resolver | 构建错误诊断修复 | 构建+调试 |
| E2E Runner | 端到端测试执行 | 测试执行 |
| Refactor Cleaner | 代码重构清理 | 代码编辑 |
| Doc Updater | 文档自动维护 | 文档编辑 |
| Go Reviewer | Go 语言专属审查 | 只读分析 |
| Python Reviewer | Python PEP 8 审查 | 只读分析 |
| Database Reviewer | SQL/ORM/迁移审查 | 数据库只读 |

**选型一句话**：想要经过实战验证的完整 Agent 编排套件，选 ECC。

**安装**：
```bash
/plugin marketplace add affaan-m/everything-claude-code
/plugin install everything-claude-code@everything-claude-code
```

**学习路径**：
```
第1步：安装 + /plan "Add user authentication" 测试多 Agent 协作
  → 预计：1-2 天

第2步：按项目语言（TypeScript/Python/Go）配置规则集，跑通审查流程
  → 预计：3-5 天

第3步：AgentShield 安全审计 + Token 优化，接入生产
  → 预计：1 周
```

---

## 三、SDD 工具三层定位（重要概念）

> 三者不是竞品，是工具链的不同层——可以组合使用

| 层级 | 工具 | 解决的问题 |
|------|------|-----------|
| **需求层** | OpenSpec / Spec-Kit | 对齐"写什么" |
| **执行层** | Superpowers / Gstack / ECC | 规范"怎么写" |
| **架构层** | GSD | 保障"持续写好" |

**组合建议**：
- 最佳拍档：OpenSpec 生成规范 → Gstack 执行开发流程 → GSD 保障长会话质量
- 官方背书：Spec-Kit 全流程 → Spec-Kit 自带质量检查
- 全家桶：Everything-Claude-Code 套件覆盖大部分场景

---

## 四、国内厂商智能体平台

### 腾讯云 ADP

| 属性 | 内容 |
|------|------|
| **全称** | 腾讯云智能体开发平台（Agent Development Platform） |
| **定位** | 企业级一站式智能体全生命周期开发与运营平台 |
| **核心框架** | LLM+RAG、Workflow、Multi-Agent 三种模式 |
| **复杂度** | ⭐⭐⭐ |

**官方**：cloud.tencent.com/product/adp

---

## 五、框架推荐规则

### AI 应用开发框架（六大主流）

```
不想写代码 → Coze（首选）/ Dify
需要私有化部署 → Dify
多 Agent 研究 → AutoGen
AI 团队写报告做调研 → CrewAI
深度定制 RAG/Agent → LangChain
生产级 AI 应用快速交付 → Dify
```

### SDD 规范驱动工具

```
问题：你最痛的是什么？

├── AI 和我理解不一致（"写什么"不一致）
│   └─ 选 OpenSpec（轻量，最易上手）

├── AI 写代码不规范（"怎么写"不规范）
│   ├── 深度用 Claude Code + 信奉 TDD → Superpowers
│   ├── 想让一人活成工程团队 → Gstack
│   ├── 想要官方背书的全流程 → Spec-Kit
│   └── 想要完整 Agent 编排套件 → Everything-Claude-Code

└── 长对话质量退化（"聊久了质量变差"）
    └─ 选 GSD（子代理隔离，上下文不腐烂）
```

### 决策树

```
START：你想解决什么问题？

├─ AI 应用开发（不想/想少量写代码）
│   ├─ 快速出 Bot 原型 → Coze
│   └─ 私有化部署 → Dify

├─ AI 应用开发（想深入写代码）
│   ├─ 多 Agent 协作研究 → AutoGen
│   ├─ 内容生产团队 → CrewAI
│   └─ 深度定制 AI 系统 → LangChain

└─ SDD 规范驱动开发
    ├─ TDD 强制执行 → Superpowers
    ├─ 虚拟工程团队 → Gstack
    ├─ 需求对齐 / 变更追踪 → OpenSpec
    ├─ 上下文不腐烂 → GSD
    ├─ 官方 SDD 全流程 → Spec-Kit
    └─ Agent 编排套件 → Everything-Claude-Code
```

---

## 六、GitHub Stars 总览

| 工具 | Stars | 类型 |
|------|-------|------|
| LangChain | 100万+ | AI 应用框架 |
| Gstack | ~69.6K | SDD 工具 |
| Superpowers | ~61K | SDD 工具 |
| Everything-Claude-Code | ~49.9K | SDD 工具 |
| Dify | ~9.8万 | AI 应用平台 |
| OpenSpec | ~26.8K | SDD 工具 |
| GSD | ~23.1K | SDD 工具 |
| Spec-Kit | 官方 | SDD 工具 |
| CrewAI | — | AI 应用框架 |
| AutoGen | — | AI 应用框架 |
| Coze（扣子） | — | AI Bot 平台 |

---

## 七、已验证产品清单

| 状态 | 产品 | 说明 |
|------|------|------|
| ✅ | Dify | 生产级 LLM 应用平台，9.8万 Stars |
| ✅ | Coze（扣子） | 字节零代码 Bot 平台 |
| ✅ | AutoGen | 微软多 Agent 协作框架 |
| ✅ | LangChain | LLM 开发框架，100万 Stars |
| ✅ | CrewAI | 多角色智能体框架 |
| ✅ | Gstack | YC CEO 开源，69.6K Stars，23 角色虚拟团队 |
| ✅ | Superpowers | SDD 工具，61K Stars，强制 TDD |
| ✅ | OpenSpec | SDD 工具，26.8K Stars，轻量规范对齐 |
| ✅ | GSD | SDD 工具，23.1K Stars，上下文不腐烂 |
| ✅ | Spec-Kit | GitHub 官方 SDD 工具包 |
| ✅ | Everything-Claude-Code | SDD 工具，49.9K Stars，13 Agent 套件 |
| ✅ | 腾讯云 ADP | 腾讯官方智能体开发平台 |
| ❌ | n8n | 已移除（工作流编排工具，非开发框架/SDD） |
| ❌ | GSDFC | 搜索无结果，已移除 |
