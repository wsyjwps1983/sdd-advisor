---
name: ai-starter
description: 当用户想要了解如何开始 AI 学习、选择开发工具组合、或描述具体 AI 应用场景时使用本技能。通过多轮对话收集场景、技术背景和约束条件，输出 IDE + 开发框架 + Skills + MCP 的最优配置方案，并附带引导式学习路径。触发词：选型、配置推荐、怎么入门、开始做AI、帮我选框架、AI入门、从哪里开始、我要做XXX智能体、配置技能、工具组合、最佳实践、前端AI转型、Web开发AI、AI开发环境。
---

# AI Starter - 智能体选型顾问

## 技能定位

帮助 AI 初学者快速确定适合自己的工具组合：**IDE + 开发框架 + Skills 包 + MCP 服务**。

用户不需要懂技术细节，只需描述使用场景和约束，系统通过多轮对话收集关键参数，输出最优配置方案 + **引导式学习路径**。

## 触发词

选型、配置推荐、怎么入门、开始做AI、帮我选框架、AI入门、从哪里开始、我要做XXX智能体、配置技能、工具组合、最佳实践、前端AI转型、Web开发AI、AI开发环境。

---

## 对话流程

### Step 1：收集核心参数（必须）

**并行追问，用户一次性回答：**

1. **你想用 AI 做什么？**（选一）
   - 前端开发 / 后端开发 / 全栈开发 / 内容创作 / 数据处理 / 售前支持 / 个人效率 / 企业自动化

2. **你有没有代码能力？**
   - 完全不懂代码 / 懂一点 / 能写代码 / 资深开发者

3. **数据隐私要求？**
   - 无所谓，可以上云 / 有要求，尽量本地部署 / 严格要求私有化

**前端专项追问（仅当场景 = "前端开发"）：**

- Q1：你主要用 Vue 还是 React？
- Q2：你现在用的是什么 IDE？
- Q3：需不需要接腾讯云或阿里云资源？

详细选项见 `references/scenario-matrix.md`。

---

### Step 2：生成推荐初稿（核心参数优先）

3 个核心参数确认后，**立即生成初稿**，不等全部追问。

查阅 `scripts/recommend.py` 或 `references/` 目录，生成推荐卡片。

**推荐卡片必须包含：**
- IDE 推荐 + 理由
- 开发框架推荐 + 学习路径（含文档链接）
- Skills 组合 + 安装命令
- MCP 服务（如有需要）
- 引导式学习路径（3 步渐进）

---

### Step 3：按需追问补充（可选）

**前端开发** → 追加 Vue/React 特定 Skills 配置（`references/skills-catalog.md`）。

**企业自动化/全栈开发** → 追问：有没有需要对接的已有工具？
- 腾讯文档 / 企业微信 / 腾讯云
- 阿里云 / 钉钉 / 自有数据库 / API / 暂无特定需求

**团队用** → 追问：大概多少人？技术背景怎样？

---

### Step 4：支持微调

用户可继续说：
- "换个框架" / "换成支持本地部署的方案"
- "我是 Vue 开发者，给我不同的推荐"
- "减少复杂度" / "增加 XX 功能"
- "**还有吗？**" → 触发 **Step 5**

---

### Step 5："还有吗？" → GitHub 增量检索

**触发**：用户说"还有吗？""还有别的吗？""没有满意的"。

**操作**：
1. 调用 `use_skill("find-skills")` 搜索场景关键词，返回适配度评分
2. **必须调用 `web_search` 工具**执行 GitHub 检索（详细 query 列表见 `references/incremental-search.md`）：
   - SDD 框架：5 条检索 query（基础 + TDD + 上下文管理 + 规范文档 + 虚拟工程师）
   - 工作流/RAG 平台：5 条检索 query（基础 + 低代码 + 私有LLM + DAG + 可视化）
3. 合并所有结果，去重，过滤已收录工具，按 Stars 降序输出

详细操作见 `references/incremental-search.md`。
输出格式见 `assets/incremental-output-template.md`。

---

## 核心推荐原则

1. **国内优先**：国内厂商产品（通义灵码、扣子、CodeBuddy）优先推荐
2. **核心参数优先**：3 个核心参数确认后立即出初稿
3. **前端细分**：必须区分 Vue/React，给出对应 Skills 配置
4. **学习路径必须**：每个框架推荐必须附学习路径，不是只给名字
5. **隐私兜底**：有隐私要求时，过滤所有云端方案
6. **渐进原则**：不懂代码的用户从 Skills 组合起步

---

## 知识库文件

| 文件 | 用途 |
|------|------|
| `references/ide-matrix.md` | IDE 能力矩阵和推荐规则 |
| `references/framework-matrix.md` | AI 应用平台（RAG+工作流）+ SDD 规范驱动工具，含 GitHub Stars |
| `references/skills-catalog.md` | Skills 目录和能力映射 |
| `references/mcp-catalog.md` | MCP 服务分类和用途 |
| `references/scenario-matrix.md` | 场景分类表 + 前端专项追问详细选项 |
| `references/incremental-search.md` | Step 5/6 完整操作手册 |
| `scripts/recommend.py` | 推荐决策引擎（可命令行运行） |
| `assets/incremental-output-template.md` | Step 5 增量检索输出模板 |
| `assets/recommendation_output.md` | 推荐卡片输出模板 |

---

## 版本说明

- **v0.8**：扩充工作流/RAG 工具至 8 个；新增 Step 5 GitHub 增量检索；新增 Step 6 find-skills 集成
- **v0.9**：Progressive Disclosure 全面优化，Step 5/6 详细内容移至 references/，SKILL.md 精简至 ~130 行
- **v1.0**：GitHub Trending 检索全面落地（web_search 工具真实调用）；recommend.py 移除未验证 MCP 服务；SKILL.md 拼写修正
- **v1.1**：recommend.py 死代码清理（Step 5 函数重组织）；normalize_stars() 处理 "15.2K" 格式；get_incremental_sdd/rag 全量 5 条检索；SKILL.md 文件名引用修正
- **v1.2**：SKILL.md Step 5 显式要求执行 web_search 工具（5条 SDD + 5条 RAG）；kills P1 Step 5 缺少工具调用指令问题
