# Skills 目录和能力映射

> 本文件覆盖 WorkBuddy Skills 市场的全部技能，重点补充前端开发类 Skills。
> v0.5 更新：Vue/React 特定 Skills 配置追问、具体安装命令和配置说明。

---

## 前端开发类 Skills（必须区分 Vue / React）

### Vue 开发者推荐组合

| Skill | 能力描述 | 安装命令 | 配置要点 | 上手难度 |
|-------|---------|---------|---------|---------|
| `frontend-design` | 前端代码生成、Vue 组件开发 | `gpushop install frontend-design` | 配置 Vue 3 + TypeScript 环境变量 | 中 |
| `playwright-cli` | 浏览器自动化，Vue 项目 E2E 测试 | `gpushop install playwright-cli` | 需安装 Playwright：`npx playwright install` | 中 |
| `web-access` | 网页抓取，Vue SSR 页面数据获取 | `gpushop install web-access` | 配置目标域名白名单 | 高 |
| `pdf` | PDF 生成，Vue 项目报告导出功能 | `gpushop install pdf` | 无需额外配置 | 低 |
| `docx` | Word 文档，Vue 项目文档生成 | `gpushop install docx` | 无需额外配置 | 低 |
| `xlsx` | Excel 处理，Vue 项目数据导出 | `gpushop install xlsx` | 无需额外配置 | 中 |

**Vue Skills 追问**：
```
当前用的是 Vue 2 还是 Vue 3？
有没有用 TypeScript？
需不需要接 Element UI / Ant Design Vue？
```

---

### React 开发者推荐组合

| Skill | 能力描述 | 安装命令 | 配置要点 | 上手难度 |
|-------|---------|---------|---------|---------|
| `frontend-design` | React 组件生成、TypeScript 支持 | `gpushop install frontend-design` | 配置 React + TS 环境，指定 TailwindCSS 偏好 | 中 |
| `playwright-cli` | 浏览器自动化，React 项目 E2E 测试 | `gpushop install playwright-cli` | 需安装 Playwright：`npx playwright install` | 中 |
| `web-access` | 网页抓取，React SSR 页面数据获取 | `gpushop install web-access` | 配置目标域名白名单 | 高 |
| `pdf` | PDF 生成，React 项目报告导出 | `gpushop install pdf` | 无需额外配置 | 低 |
| `docx` | Word 文档，React 项目文档生成 | `gpushop install docx` | 无需额外配置 | 低 |
| `xlsx` | Excel 处理，React 项目数据导出 | `gpushop install xlsx` | 无需额外配置 | 中 |

**React Skills 追问**：
```
用的是 Create React App 还是 Next.js / Vite？
有没有用 TypeScript？
需不需要接 Ant Design / Material UI？
```

---

## 前端 Skills 详细配置指南

### Vue 3 + TypeScript + Element Plus 配置

```bash
# 环境变量配置（~/.workbuddy/config.env）
VUE_VERSION=3
TYPESCRIPT=true
UI_FRAMEWORK=element-plus
TAILWIND=false
API_MODE=rest  # 或 graphql
```

**推荐 Skills 组合**：
```
核心：frontend-design + playwright-cli
扩展：web-access（数据爬取）+ pdf/docx（文档导出）
高阶：xlsx（数据处理）+ playwright-cli（E2E测试）
```

---

### React + TypeScript + Ant Design 配置

```bash
# 环境变量配置
REACT_FRAMEWORK=nextjs  # 或 cra/vite
TYPESCRIPT=true
UI_FRAMEWORK=antd
TAILWIND=false
API_MODE=rest
```

**推荐 Skills 组合**：
```
核心：frontend-design + playwright-cli
扩展：web-access + pdf/docx
高阶：xlsx + playwright-cli
```

---

## 全场景 Skills 分类速查

### 内容创作类

| Skill | 能力描述 | 安装命令 | 适用场景 |
|-------|---------|---------|---------|
| `ljg-writes` | 深度写作引擎 | `gpushop install ljg-writes` | 长文、报告、公众号文章 |
| `ljg-card` | 内容卡片化 | `gpushop install ljg-card` | 信息图、PPT素材、视觉笔记 |
| `ljg-plain` | 简洁白话改写 | `gpushop install ljg-plain` | 内容通俗化、去AI味 |
| `FBS-BookWriter` | 书籍/手册生产 | `gpushop install FBS-BookWriter` | 3万字以上长篇出版 |

### 售前支持类

| Skill | 能力描述 | 安装命令 | 适用场景 |
|-------|---------|---------|---------|
| `pre-sales-engineer-assistant` | 售前全流程 | `gpushop install pre-sales-engineer-assistant` | 标书、方案、POC测试、竞品分析 |
| `ljg-roundtable` | 圆桌讨论 | `gpushop install ljg-roundtable` | 决策分析、多角度辩论 |

### 个人效率类

| Skill | 能力描述 | 安装命令 | 适用场景 |
|-------|---------|---------|---------|
| `ljg-travel` | 旅行研究 | `gpushop install ljg-travel` | 博物馆功课、古建功课 |
| `腾讯文档` | 腾讯文档操作 | `gpushop install 腾讯文档` | 文档创建、编辑、管理 |
| `腾讯ima` | 知识库管理 | `gpushop install 腾讯ima` | 笔记、知识搜索、资料整理 |

### 开发提效类

| Skill | 能力描述 | 安装命令 | 适用场景 |
|-------|---------|---------|---------|
| `frontend-design` | 前端代码生成 | `gpushop install frontend-design` | React/Vue/Web界面、快速原型 |
| `ljg-paper` | 论文阅读 | `gpushop install ljg-paper` | 学术论文、技术报告分析 |
| `pdf` | PDF处理 | `gpushop install pdf` | 读取、合并、OCR、填写表单 |
| `docx` | Word文档 | `gpushop install docx` | 创建、编辑、格式化文档 |
| `xlsx` | Excel处理 | `gpushop install xlsx` | 数据清洗、公式、图表 |
| `pptx` | PPT制作 | `gpushop install pptx` | 幻灯片创建、模板应用 |

### 系统工具类

| Skill | 能力描述 | 安装命令 | 适用场景 | 风险等级 |
|-------|---------|---------|---------|---------|
| `web-access` | 浏览器自动化 | `gpushop install web-access` | 网页抓取、表单填写、登录态操作 | ⚠️ 高 |
| `playwright-cli` | Playwright 操控 | `gpushop install playwright-cli` | 代码级浏览器操控、E2E测试 | 低 |
| `浏览器自动化` | Playwright 浏览器操控，代码级 E2E 测试 | `gpushop install playwright-cli` | 浏览器操作、截图、表单 | 低 |

---

## Skills 组合决策树

```
START：用户核心场景？
├─ 前端开发
│   ├─ Vue → frontend-design + playwright-cli
│   │         + web-access（按需）+ pdf/docx（按需）
│   └─ React → frontend-design + playwright-cli
│              + web-access（按需）+ pdf/docx（按需）
├─ 内容创作
│   └─ ljg-writes + ljg-card + ljg-plain
├─ 售前/投标
│   └─ pre-sales-engineer-assistant + ljg-roundtable + docx
├─ 数据处理
│   └─ xlsx + pdf + web-access
├─ 旅行/生活
│   └─ ljg-travel
├─ 技术研究
│   └─ ljg-paper + web-access + pdf
└─ 企业自动化
    └─ 按具体场景组合 Skills + MCP
```

---

## Skills 安装命令汇总

```bash
# 前端开发必备
gpushop install frontend-design
gpushop install playwright-cli

# 内容创作必备
gpushop install ljg-writes
gpushop install ljg-card
gpushop install ljg-plain

# 售前支持必备
gpushop install pre-sales-engineer-assistant
gpushop install ljg-roundtable

# 文档处理必备
gpushop install docx
gpushop install xlsx
gpushop install pdf
gpushop install pptx

# 系统工具
gpushop install web-access        # ⚠️ 需安全确认
gpushop install 腾讯文档
gpushop install 腾讯ima

# AI 研究
gpushop install ljg-paper
```

---

## 待补充 Skills（v0.5 后迭代）

- [ ] Vue 3 + Pinia 状态管理 Skills
- [ ] Next.js 全栈开发 Skills
- [ ] React Native / Flutter 移动端 Skills
- [ ] 企业微信集成 Skill
- [ ] 数据库操作 Skill（MySQL/MongoDB/PostgreSQL）
- [ ] 邮件处理 Skill
- [ ] 日历管理 Skill
