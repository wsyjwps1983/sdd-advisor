# Architecture — 仓库架构说明

本文档说明 sdd-advisor 仓库的整体架构和各模块关系。

---

## 整体定位

`sdd-advisor` 是一个**知识 + 工具的混合仓库**：

- 不是代码库，而是可直接使用的**文档和模板包**
- 不是课程，而是**落地的检查清单和操作手册**
- 不是单一工具，而是**配套 Skills 套件的完整工具链**

目标用户：10-15 人规模的研发团队负责人 / 架构师，正在推动团队 AI 转型。

---

## 模块关系图

```
sdd-advisor/
│
├── SKILL.md                    ← 仓库级 Skill 入口（sdd-advisor）
│
├── sdd-specs/                  ← SDD 规范层核心资产
│   ├── CLAUDE.md               ← 面向 AI 工具的入口规范
│   ├── SPEC.md                 ← 面向团队的项目规范模板
│   └── review-checklist.md     ← AI 代码 Review 操作手册
│
├── weekly-checklists/           ← SDD 流程层执行手册
│   ├── W1~W2/                  ← 第一阶段：建底座
│   ├── W3~W4/                  ← 第二阶段：跑闭环
│   └── W5~W6/                  ← 第三阶段：出成果
│
├── ai-log-templates/            ← SDD 度量层数据工具
│   ├── usage-log.md            ← 轻量日志（Git 维护）
│   └── usage-log.xlsx          ← 统计日志（数据分析）
│
├── skills/                      ← AI 开发环境选型 Skill 套件
│   ├── ai-starter/             ← Skill 1: 环境配置推荐
│   └── skills-advisor/         ← Skill 2: Skills 组合推荐引擎
│       ├── SKILL.md            ← Skill 定义
│       ├── src/                ← 推荐引擎源码
│       └── reference/          ← 静态知识库
│
└── docs/                        ← 配套说明文档
    ├── GETTING_STARTED.md      ← 快速上手（按场景）
    ├── SDD_GUIDE.md            ← SDD 方法论说明
    └── ARCHITECTURE.md         ← 本文件
```

---

## 各模块依赖关系

```
skills/ai-starter
    ↓ 推荐配置
skills/skills-advisor
    ↓ 推荐组合
sdd-specs/*
    ↓ 提供规范约束
weekly-checklists/*
    ↓ 推动执行落地
ai-log-templates/*
    ↓ 记录执行数据
SDD 度量指标
    ↓ 反馈优化
sdd-specs/* (迭代修订)
```

---

## 内容来源

| 内容 | 来源 |
|------|------|
| SDD 规范模板 | 基于 everything-claude-code / GSD / GitHub Spec-Kit 改造 |
| AI 使用日志 | 原创 |
| W1-W6 检查清单 | 基于「程序员 AI 转型」系列公众号文章第 08 篇 |
| ai-starter Skill | 原 skills-advisor 项目 |
| skills-advisor Skill | 原 skills-advisor 项目（src/ + reference/） |
| SDD Guide | 基于公众号系列第 03/04/05 篇提炼 |

---

## GitHub 发布注意

- 仓库名：`sdd-advisor`
- License：MIT
- 建议创建 Release：v0.2.0，包含完整 SDD 工具包
- 建议 Topics：`sdd`、`ai-development`、`developer-tools`、`specification-driven`
