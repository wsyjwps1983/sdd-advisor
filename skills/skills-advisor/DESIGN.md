# Skills Advisor - 详细设计文档

**版本**：v0.1  
**创建日期**：2026-04-11  
**作者**：老严团队

---

## 一、技能概述

### 1.1 定位
**Skills Advisor** 是一个"AI 开发环境配置顾问"，通过多轮对话帮助用户基于角色、场景、技术栈，生成标准化的 Skills 配置方案。

### 1.2 目标用户
| 用户群体 | 规模 | 核心痛点 |
|----------|------|----------|
| 团队内研发 | 已知具体用户 | 有 Skills 不会用，用不好 |
| 公众号读者 | 持续增长 | 不知道怎么搭配环境、选 Skills |

### 1.3 核心价值
> **在正确的时间，给正确的人，推荐正确的技能组合**

不是泛泛而谈"有哪些 Skills"，而是基于：
- **角色**（前端/后端/测试/运维/全栈）
- **场景**（新项目/接手老项目/加测试/写文档...）
- **技术栈**（React/Vue/Go/Python...）

给出**精简、可执行**的建议。

---

## 二、对话流程设计

### 2.1 整体流程

```
用户进入对话
    ↓
第 1 轮：IDE 类型
    ↓
第 2 轮：角色 + 技术栈
    ↓
第 3 轮：场景 + 任务
    ↓
第 4 轮：生成推荐方案
    ↓
用户复制方案，对话结束
```

### 2.2 每轮详细设计

#### 第 1 轮：IDE 类型

**目标**：了解用户开发环境

**问题**：
```
你好！我是 Skills Advisor，帮你配置最适合的 AI 开发环境。

首先，请问你用什么 IDE？
- Claude Code
- Cursor
- Trae
- 其他（请说明）
```

**状态记录**：
```typescript
{
  ide: "cursor" | "claude-code" | "trae" | "other",
  ideNote?: string  // 当选择"其他"时的备注
}
```

---

#### 第 2 轮：角色 + 技术栈

**目标**：了解用户身份和技术背景

**问题**：
```
好的，了解了。接下来两个问题：

1. 你的主要角色是？
   - 前端开发
   - 后端开发
   - 测试工程师
   - 运维/DevOps
   - 全栈开发
   - 其他（请说明）

2. 你主要用什么技术栈？
   （比如：React + TypeScript、Vue3、Go 微服务、Python 数据分析...）
```

**状态记录**：
```typescript
{
  role: "frontend" | "backend" | "test" | "devops" | "fullstack" | "other",
  roleNote?: string,
  techStack: string[]  // 用户输入的技术栈，需要解析
}
```

---

#### 第 3 轮：场景 + 任务

**目标**：了解用户当前具体任务

**问题**：
```
明白了。最后两个问题：

1. 你当前的主要任务是？
   - 从 0 开始新项目
   - 接手老项目
   - 添加新功能
   - 写测试用例
   - 生成文档
   - 代码审查/优化
   - 其他（请说明）

2. 有没有特定需求或关注点？
   （比如：性能优化、安全合规、团队协作、快速上线...）
```

**状态记录**：
```typescript
{
  scenario: "new-project" | "legacy-code" | "new-feature" | "testing" | "docs" | "review" | "other",
  scenarioNote?: string,
  requirements: string[]  // 特定需求列表
}
```

---

#### 第 4 轮：生成推荐方案

**目标**：综合评判，输出推荐方案

**处理逻辑**：
1. 检索静态知识库，匹配预定义组合
2. 调用 `find skills` 实时检索最新技能
3. 综合评判引擎评分排序
4. 生成结构化推荐方案

**输出格式**：见第 4 节

---

### 2.3 对话状态机

```typescript
interface DialogueState {
  stage: 'collecting-ide' | 'collecting-role' | 'collecting-scenario' | 'generating';
  userProfile: UserProfile;
}

interface UserProfile {
  ide: string;
  ideNote?: string;
  role: string;
  roleNote?: string;
  techStack: string[];
  scenario: string;
  scenarioNote?: string;
  requirements: string[];
}
```

---

## 三、Reference 文件格式规范

### 3.1 目录结构

```
reference/
├── combos/              # 预定义技能组合
│   ├── frontend-new-project.json
│   ├── frontend-legacy-code.json
│   ├── backend-new-project.json
│   ├── backend-legacy-code.json
│   ├── test-automation.json
│   ├── devops-k8s.json
│   └── fullstack-saas.json
├── roles/               # 角色定义
│   ├── frontend.json
│   ├── backend.json
│   ├── test.json
│   ├── devops.json
│   └── fullstack.json
└── best-practices/      # 最佳实践文档
    ├── frontend.md
    ├── backend.md
    └── testing.md
```

---

### 3.2 技能组合文件格式

```json
{
  "id": "frontend-new-project",
  "name": "前端新项目套餐",
  "description": "适合从 0 开始的前端项目，2-3 天快速搭建",
  
  "matchRules": {
    "role": ["frontend", "fullstack"],
    "scenario": ["new-project"],
    "techStack": ["react", "vue", "typescript", "javascript"]
  },
  
  "skills": [
    {
      "id": "react-best-practices",
      "name": "React 最佳实践",
      "source": "vercel-labs/agent-skills@react-best-practices",
      "reason": "提供 React 项目结构和编码规范",
      "usage": "项目初始化后运行，生成标准目录结构",
      "priority": 1,
      "category": "project-structure"
    },
    {
      "id": "component-test-generator",
      "name": "组件测试生成器",
      "source": "testing-skills@component-test-generator",
      "reason": "自动生成组件测试用例",
      "usage": "写完组件后运行，生成测试文件",
      "priority": 2,
      "category": "testing"
    }
  ],
  
  "notes": "此套餐适合 React/Vue 前端项目，如果是 TypeScript 项目，建议额外添加 ts-doc-generator",
  "estimatedTime": "2-3 天",
  "difficulty": "入门"
}
```

---

### 3.3 角色定义文件格式

```json
{
  "id": "frontend",
  "name": "前端开发",
  "description": "负责 Web 前端界面开发",
  
  "commonTechStacks": [
    "react", "vue", "angular", "typescript", "javascript",
    "webpack", "vite", "tailwind", "sass"
  ],
  
  "commonScenarios": [
    "new-project", "legacy-code", "new-feature", "testing", "docs"
  ],
  
  "defaultCombos": [
    "frontend-new-project",
    "frontend-legacy-code"
  ]
}
```

---

### 3.4 最佳实践文档格式

```markdown
# 前端开发最佳实践

## 项目结构规范
- 使用标准目录结构
- 组件命名规范
- 文件组织方式

## 测试规范
- 单元测试覆盖率要求
- E2E 测试策略
- Mock 数据管理

## 常用 Skills 使用技巧
### react-best-practices
- 最佳使用时机
- 常见配置选项
- 问题排查

### component-test-generator
- 支持的测试框架
- 自定义测试模板
- 集成 CI/CD
```

---

## 四、评判引擎评分规则

### 4.1 评分维度

| 维度 | 权重 | 说明 |
|------|------|------|
| 角色匹配度 | 30% | Skills 是否适合用户角色 |
| 场景匹配度 | 25% | Skills 是否解决当前任务 |
| 技术栈匹配度 | 25% | Skills 是否支持用户技术栈 |
| 技能热度 | 10% | Skills 安装量/使用量 |
| 技能新鲜度 | 10% | Skills 最后更新时间 |

### 4.2 评分公式

```typescript
function calculateScore(skill, userProfile): number {
  const roleScore = matchRole(skill, userProfile.role) * 0.30;
  const scenarioScore = matchScenario(skill, userProfile.scenario) * 0.25;
  const techScore = matchTechStack(skill, userProfile.techStack) * 0.25;
  const popularityScore = normalizePopularity(skill.installs) * 0.10;
  const freshnessScore = normalizeFreshness(skill.lastUpdated) * 0.10;
  
  return roleScore + scenarioScore + techScore + popularityScore + freshnessScore;
}
```

### 4.3 匹配规则

#### 角色匹配
```typescript
function matchRole(skill, userRole): number {
  if (skill.matchRules.role.includes(userRole)) return 1.0;
  if (skill.matchRules.role.includes('all')) return 0.5;
  return 0.0;
}
```

#### 场景匹配
```typescript
function matchScenario(skill, userScenario): number {
  if (skill.matchRules.scenario.includes(userScenario)) return 1.0;
  if (skill.matchRules.scenario.includes('all')) return 0.5;
  return 0.0;
}
```

#### 技术栈匹配
```typescript
function matchTechStack(skill, userTechStack): number {
  const skillTechs = skill.matchRules.techStack || [];
  const matches = userTechStack.filter(tech => 
    skillTechs.some(skillTech => 
      skillTech.toLowerCase().includes(tech.toLowerCase())
    )
  );
  return matches.length / Math.max(userTechStack.length, 1);
}
```

---

## 五、输出格式规范

### 5.1 结构化回复模板

```markdown
## 🎯 你的 Skills 配置方案

### 你的环境
- **IDE**: {ide}
- **角色**: {role}
- **场景**: {scenario}
- **技术栈**: {techStack.join(', ')}

---

### 推荐 Skills（{skills.length}个）

#### {priority}. {skill.name}
- **来源**: `{skill.source}`
- **安装命令**: `npx skills add {skill.source}`
- **推荐理由**: {skill.reason}
- **基本用法**: {skill.usage}
- **预计耗时**: {skill.estimatedTime}

---

### 使用建议

1. **优先安装**: {topPrioritySkill}
2. **注意事项**: {notes}
3. **常见问题**: 参考 {bestPracticeLink}

---

### 下一步

1. 复制上面的安装命令，在终端运行
2. 按照每个 Skills 的用法说明开始使用
3. 遇到问题可以随时再来问我

祝你开发顺利！🚀
```

---

### 5.2 输出示例

```markdown
## 🎯 你的 Skills 配置方案

### 你的环境
- **IDE**: Cursor
- **角色**: 前端开发
- **场景**: 从 0 开始新项目
- **技术栈**: React, TypeScript

---

### 推荐 Skills（4 个）

#### 1. React 最佳实践
- **来源**: `vercel-labs/agent-skills@react-best-practices`
- **安装命令**: `npx skills add vercel-labs/agent-skills@react-best-practices`
- **推荐理由**: 提供 React 项目结构和编码规范，适合新项目快速搭建
- **基本用法**: 项目初始化后运行，生成标准目录结构
- **预计耗时**: 30 分钟

#### 2. TypeScript 文档生成器
- **来源**: `docs-skills@ts-doc-generator`
- **安装命令**: `npx skills add docs-skills@ts-doc-generator`
- **推荐理由**: 自动生成 TypeScript 类型文档，减少手动维护
- **基本用法**: 写完类型定义后运行，生成 API 文档
- **预计耗时**: 1 小时

#### 3. 组件测试生成器
- **来源**: `testing-skills@component-test-generator`
- **安装命令**: `npx skills add testing-skills@component-test-generator`
- **推荐理由**: 自动生成组件测试用例，提升测试覆盖率
- **基本用法**: 写完组件后运行，生成测试文件
- **预计耗时**: 2 小时

#### 4. 代码审查助手
- **来源**: `review-skills@code-reviewer`
- **安装命令**: `npx skills add review-skills@code-reviewer`
- **推荐理由**: 自动审查代码质量，发现潜在问题
- **基本用法**: 提交代码前运行，生成审查报告
- **预计耗时**: 1 小时

---

### 使用建议

1. **优先安装**: React 最佳实践（项目搭建基础）
2. **注意事项**: 测试生成器需要配置 Jest 或 Vitest
3. **常见问题**: 参考《前端开发最佳实践》文档

---

### 下一步

1. 复制上面的安装命令，在终端运行
2. 按照每个 Skills 的用法说明开始使用
3. 遇到问题可以随时再来问我

祝你开发顺利！🚀
```

---

## 六、技术实现方案

### 6.1 技能目录结构

```
skills-advisor/
├── SKILL.md                 # 技能描述（对外）
├── DESIGN.md                # 设计文档（对内）
├── package.json             # 依赖配置
├── src/
│   ├── index.ts             # 入口文件
│   ├── advisor.ts           # 主逻辑
│   ├── dialogue.ts          # 对话状态机
│   ├── evaluator.ts         # 综合评判引擎
│   ├── formatter.ts         # 输出格式化
│   └── types.ts             # 类型定义
├── reference/
│   ├── combos/              # 预定义技能组合
│   ├── roles/               # 角色定义
│   └── best-practices/      # 最佳实践文档
└── README.md                # 使用说明
```

### 6.2 核心模块职责

| 模块 | 职责 |
|------|------|
| `dialogue.ts` | 管理对话状态，处理用户输入，决定下一轮问题 |
| `advisor.ts` | 协调各模块，处理主流程 |
| `evaluator.ts` | 检索静态库 + 动态检索，综合评判评分 |
| `formatter.ts` | 生成结构化输出 |
| `types.ts` | 定义 TypeScript 类型 |

### 6.3 外部依赖

```json
{
  "dependencies": {
    "glob": "^10.0.0"
  },
  "devDependencies": {
    "typescript": "^5.0.0",
    "@types/node": "^20.0.0"
  }
}
```

### 6.4 关键 API

#### 检索静态库
```typescript
function loadStaticCombos(): Promise<Combo[]> {
  // 读取 reference/combos/*.json
}
```

#### 调用 find skills
```typescript
async function findDynamicSkills(query: string): Promise<Skill[]> {
  const { execSync } = require('child_process');
  const output = execSync(`npx skills find ${query}`, { encoding: 'utf-8' });
  return parseSkillsOutput(output);
}
```

#### 综合评判
```typescript
function evaluateAndRank(
  userProfile: UserProfile,
  staticCombos: Combo[],
  dynamicSkills: Skill[]
): RankedSkill[] {
  // 实现评分逻辑
}
```

---

## 七、后续扩展计划

### 7.1 短期（v0.2）
- [ ] 补充 10+ 个预定义技能组合
- [ ] 完善最佳实践文档
- [ ] 优化评分规则

### 7.2 中期（v0.3）
- [ ] 支持向量化检索（参考 UI/UX/Pro.Max 技能）
- [ ] 支持多轮追问（用户对推荐不满意时）
- [ ] 添加用户反馈机制

### 7.3 长期（v1.0）
- [ ] 支持 Skills 使用教程
- [ ] 支持 Skills 配置模板生成
- [ ] 支持团队协作场景

---

## 八、风险与应对

| 风险 | 影响 | 应对措施 |
|------|------|----------|
| skills.sh API 不稳定 | 动态检索失败 | 降级为仅用静态库 |
| 技能组合过时 | 推荐不准确 | 定期更新静态库 |
| 用户输入不规范 | 解析失败 | 添加输入校验和引导 |

---

## 九、验收标准

### 9.1 功能验收
- [ ] 能完成 4 轮对话收集用户信息
- [ ] 能检索静态库匹配预定义组合
- [ ] 能调用 find skills 动态检索
- [ ] 能生成结构化推荐方案

### 9.2 质量验收
- [ ] 推荐方案合理，符合用户场景
- [ ] 输出格式清晰，易于理解和执行
- [ ] 对话流畅，无卡顿或错误

### 9.3 用户体验验收
- [ ] 新手用户能独立完成配置
- [ ] 老手用户能快速获得所需信息
- [ ] 输出内容可复制、可执行

---

**文档结束**
