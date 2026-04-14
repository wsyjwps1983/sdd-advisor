---
name: skills-advisor
description: AI 开发环境选型顾问。通过多轮对话，基于角色/场景/技术栈，生成标准化的 Skills + IDE + MCP 配置方案，并附带引导式学习路径。触发词：选型、配置推荐、怎么入门、开始做AI、帮我选框架、AI入门、从哪里开始、我要做XXX智能体、配置技能、工具组合。
version: "0.1.0"
triggerPatterns:
  - "帮我配置开发环境"
  - "我应该装哪些 Skills"
  - "推荐 Skills 组合"
  - "不知道用什么 Skills"
  - "skills advisor"
  - "配置 AI IDE"
  - "AI开发环境选型"
  - "选型"
---

# Skills Advisor — AI 开发环境选型顾问

通过多轮对话，帮助开发者找到最适合的 Skills + IDE + MCP 组合。

## 何时使用

当用户遇到以下情况时使用：
- 不知道应该安装哪些 Skills
- 需要针对特定角色/场景的 Skills 推荐
- 刚入门 AI 开发，不知道从哪里开始
- 想配置完整的 AI 开发环境

## 对话流程

**阶段一：收集信息**
1. IDE 类型 → Claude Code / Cursor / Trae / 其他
2. 角色 + 技术栈 → 前端/后端/测试/运维/全栈
3. 场景 + 任务 → 新项目/接手老项目/写测试/生成文档...
4. 约束条件 → 团队规模/安全要求/预算限制

**阶段二：生成方案**
- 从 `reference/combos/` 静态库快速匹配
- 从 `reference/` 加载角色定义和最佳实践
- 生成含星级评分、安装命令、用法说明的完整方案

## 核心文件

- `src/index.ts` — 主入口，多轮对话驱动
- `src/dialogue.ts` — 对话状态机
- `src/evaluator.ts` — 5 维评分引擎（角色/场景/技术栈/热度/新鲜度）
- `src/formatter.ts` — 输出格式化
- `src/types.ts` — 类型定义
- `reference/combos/` — 预定义技能组合库
- `reference/roles/` — 角色定义库
- `reference/best-practices/` — 最佳实践库

## 输出示例

```markdown
## 你的 AI 开发环境配置方案

### 你的环境
- **IDE**: Claude Code
- **角色**: 前端开发
- **场景**: 从 0 开始新项目
- **技术栈**: React, TypeScript

### 推荐 Skills（按优先级排序）

#### ⭐⭐⭐⭐⭐ ai-starter
- **用途**: AI 开发环境一键配置
- **安装**: `npx skills add ai-starter`
- **推荐理由**: 根据你的场景自动推荐 IDE + 框架 + Skills 最优组合

#### ⭐⭐⭐⭐ claude-code-best-practices
- **用途**: Claude Code 最佳实践
- **安装**: `npx skills add vercel-labs/agent-skills@claude-code`
- **推荐理由**: 提供 Claude Code 项目结构和编码规范
```

## 扩展方式

- 添加技能组合：在 `reference/combos/` 下创建 JSON 文件
- 添加角色定义：在 `reference/roles/` 下创建 JSON 文件
- 添加最佳实践：在 `reference/best-practices/` 下创建 Markdown 文件
