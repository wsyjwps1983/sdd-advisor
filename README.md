# SDD Advisor

**Specification-Driven Development 落地工具包** — 帮助 10-15 人研发团队在 6 周内完成 AI 转型。

配套公众号「程序员 AI 转型」系列文章，提供可直接使用的 SDD 规范模板、AI 使用日志、6 周检查清单，以及配套的 AI 开发环境选型 Skill。

---

## 两大模块

### 模块一：SDD 工具包（核心）

开箱即用的 SDD 落地资源，无需从零编写。

| 目录 | 内容 |
|------|------|
| `sdd-specs/` | SDD 规范模板（3 个文件） |
| `ai-log-templates/` | AI 使用日志（Markdown + Excel） |
| `weekly-checklists/` | W1-W6 每周检查清单（6 个文件） |

### 模块二：Skills 套件

配套的 AI 开发环境选型 Skills，帮你快速配置工具链。

| Skill | 用途 |
|-------|------|
| `skills/ai-starter/` | AI 开发环境一键选型与配置 |
| `skills/skills-advisor/` | Skills 组合推荐引擎 |

---

## 快速上手

### 第一步：选定团队规模

| 团队规模 | 推荐工具链 | 对应规范 |
|---------|-----------|---------|
| <5 人 | everything-claude-code | `sdd-specs/CLAUDE.md` |
| 5-15 人 | GSD | `sdd-specs/SPEC.md` |
| >15 人 | GitHub Spec-Kit + BMAD | `sdd-specs/SPEC.md`（企业版） |

### 第二步：复制规范模板

```bash
# 复制入口规范
cp sdd-specs/CLAUDE.md /your-project/

# 复制项目级规范
cp sdd-specs/SPEC.md /your-project/docs/

# 复制 Review 清单
cp sdd-specs/review-checklist.md /your-project/docs/
```

### 第三步：启动 6 周转型

按 `weekly-checklists/W1-checklist.md` 开始，一周一周推进。

---

## 目录结构

```
sdd-advisor/
├── README.md              ← 本文件
├── SKILL.md               ← sdd-advisor Skill 定义
├── LICENSE
│
├── sdd-specs/             ← ⭐ SDD 规范模板
│   ├── CLAUDE.md          ← 入口规范（Claude Code 专用）
│   ├── SPEC.md            ← 项目级规范模板
│   └── review-checklist.md ← AI 代码 Review 清单
│
├── ai-log-templates/       ← ⭐ AI 使用日志
│   ├── usage-log.md       ← Markdown 版（轻量）
│   └── usage-log.xlsx      ← Excel 版（适合统计）
│
├── weekly-checklists/       ← ⭐ W1-W6 检查清单
│   ├── W1-checklist.md    ← 选工具，配环境
│   ├── W2-checklist.md    ← 选代表，建规范草稿
│   ├── W3-checklist.md     ← 试点任务，强制 Review
│   ├── W4-checklist.md    ← 沉淀规范，出第一版
│   ├── W5-checklist.md    ← 收集数据，算效率基线
│   └── W6-checklist.md    ← 内部演示，固化流程
│
├── skills/                  ← ⭐ Skills 套件
│   ├── ai-starter/         ← AI 开发环境一键选型
│   └── skills-advisor/    ← Skills 组合推荐引擎
│
└── docs/                   ← 说明文档
    ├── GETTING_STARTED.md ← 快速上手指南
    ├── SDD_GUIDE.md       ← SDD 方法论说明
    └── ARCHITECTURE.md    ← 仓库架构说明
```

---

## 公众号系列

本仓库配套「程序员 AI 转型」公众号系列（共 8 篇）：

| # | 标题 |
|---|------|
| 01 | 跑通之路 |
| 02 | 转型本质 |
| 03 | 没有规范的 AI 开发更危险 |
| 04 | 基于开源构建 SDD 工具集 |
| 05 | Harness + SDD：不是替代，是分层 |
| 06 | 怎么写让 AI 稳定产出的规范 |
| 07 | 怎么证明 AI 转型真的有效 |
| 08 | 6周落地：十几人团队的 AI 转型路线图 |

公众号搜索：**爱捣鼓的老严**

---

## 版本历史

- **v0.2.0** (2026-04-14) — 首次发布完整工具包
  - 新增 `sdd-specs/` SDD 规范模板
  - 新增 `ai-log-templates/` AI 使用日志双版
  - 新增 `weekly-checklists/` W1-W6 完整检查清单
  - 新增 `skills/ai-starter/` AI 开发环境选型 Skill
  - 新增 `skills/skills-advisor/` Skills 推荐引擎
  - 新增配套文档（GETTING_STARTED / SDD_GUIDE / ARCHITECTURE）

## License

MIT
