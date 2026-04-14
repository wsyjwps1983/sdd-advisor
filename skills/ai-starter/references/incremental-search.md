# Step 5 & Step 6 详细内容

> 本文件为 SKILL.md Step 5/6 的完整操作手册，符合 Progressive Disclosure 原则。
> 仅在用户触发"还有吗？"或需要 Skills 评分时加载。

---

## Step 5："还有吗？"追问 → GitHub Trending 增量检索

### 触发条件

用户说"还有吗？""还有别的吗？""没有满意的""再推荐一些"时触发。

### GitHub Trending 检索策略（必须用 web_search 工具）

> ⚠️ 必须使用 `web_search` 工具执行真实搜索，不能用伪代码占位。
> 每次检索后从结果中提取：仓库名、Stars 数、一句话描述、GitHub 链接。

#### SDD 框架检索（按细分场景各搜一条）

| 检索优先级 | web_search query | 目的 |
|-----------|-----------------|------|
| 🥇 基础检索 | `site:github.com "spec driven" OR "SDD" AI coding assistant stars:>1000` | SDD 框架全量 |
| 🥈 TDD 相关 | `site:github.com TDD AI coding assistant stars:>5000` | 高星 AI 辅助 TDD |
| 🥉 上下文管理 | `site:github.com "context management" AI coding stars:>3000` | 长会话上下文管理 |
| 规范文档 | `site:github.com "spec document" AI developer stars:>2000` | 规范驱动 AI 开发 |
| 虚拟工程师 | `site:github.com "multi-agent" coding team "virtual engineer" stars:>1000` | Multi-Agent 虚拟工程团队 |

**过滤条件**：
- Stars > 10K 优先
- 最近 2 年有更新
- 排除已收录工具（Dify/Coze/RAGFlow/Gstack/Superpowers/ECC/OpenSpec/GSD/Spec-Kit）
- 开源项目优先

#### 工作流/RAG 平台检索

| 检索优先级 | web_search query | 目的 |
|-----------|-----------------|------|
| 🥇 基础检索 | `site:github.com "RAG" "knowledge base" workflow agent LLM stars:>5000` | RAG 平台全量 |
| 🥈 低代码 | `site:github.com "low-code" LLM workflow automation stars:>3000` | 低代码工作流 |
| 🥉 私有 LLM | `site:github.com "private LLM" knowledge base RAG stars:>2000` | 私有化 RAG |
| DAG 工作流 | `site:github.com "DAG workflow" AI agent framework stars:>3000` | DAG 编排框架 |
| 可视化构建 | `site:github.com "visual workflow" LLM RAG builder stars:>2000` | 可视化 RAG 搭建 |

**过滤条件**：
- Stars > 5K 优先
- 排除已收录工具（Dify/RAGFlow/AnythingLLM/Flowise/FastGPT/MaxKB/QAnything）
- 区分开源版/闭源版

### 检索操作模板（直接复制执行）

```
# SDD 框架 - GitHub 搜索（执行 web_search）
query: site:github.com "spec driven" OR "SDD" AI coding assistant stars:>1000
max_results: 10

# RAG 平台 - GitHub 搜索（执行 web_search）
query: site:github.com "RAG" "knowledge base" workflow agent LLM stars:>5000
max_results: 10
```

### 结果处理流程

1. **提取字段**：`name` / `stars` / `description` / `url`
2. **过滤**：去掉 Stars 不达标的、已收录的
3. **排序**：按 Stars 降序
4. **去重**：同仓库取最高 Stars 的记录

### 输出格式模板

```markdown
## 🔍 GitHub Trending 增量结果（按 Stars 排序）

### SDD 框架新增
| 工具 | Stars | 描述 | 链接 |
|------|-------|------|------|
| RepoName | 15.2K | 一句话描述 | github.com/xxx |

### 工作流/RAG 平台新增
| 平台 | Stars | 描述 | 链接 |
|------|-------|------|------|
| RepoName | 28.5K | 一句话描述 | github.com/xxx |
```

---

## Step 6：Skills 适配度评分

### 触发时机

在生成 Skills 推荐时，始终调用 `use_skill("find-skills")` 进行增量搜索，并输出适配度评分。

### 评分维度（5 分制）

| 维度 | 说明 | 评分标准 |
|------|------|---------|
| 场景匹配 | Skill 是否覆盖用户描述的核心场景 | ⭐⭐⭐⭐⭐ 完全匹配 / ⭐⭐⭐⭐ 部分匹配 / ⭐⭐⭐ 边缘相关 |
| 技术栈匹配 | Skill 是否支持用户的语言/框架/工具 | ⭐⭐⭐⭐⭐ 原生支持 / ⭐⭐⭐⭐ 兼容 / ⭐⭐⭐ 需配置 |
| 上手难度 | 用户能否在 30 分钟内跑通 | ⭐⭐⭐⭐⭐ 开箱即用 / ⭐⭐⭐ 需配置 / ⭐⭐ 有门槛 |
| 国内可用性 | 是否国内用户友好 | ⭐⭐⭐⭐⭐ 官方中文 / ⭐⭐⭐ 有中文文档 / ⭐⭐ 仅英文 |
| 社区活跃度 | 最近更新时间、Issue 处理速度 | ⭐⭐⭐⭐⭐ 月更 / ⭐⭐⭐ 季度更新 / ⭐⭐ 年更 |

### 评分输出格式

```markdown
## Skills 适配度评分

| Skill | 场景匹配 | 技术栈 | 上手难度 | 国内可用 | 社区 | 总分 |
|-------|---------|--------|---------|---------|------|------|
| frontend-design | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | **4.4/5** |
| playwright-cli | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | **3.8/5** |
| web-access | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | **3.6/5** |
```

### 使用方式

**始终执行**：
1. 在生成 Skills 推荐前，调用 `use_skill("find-skills")` 搜索用户场景关键词
2. 将搜索结果与本地 `skills-catalog.md` 合并去重
3. 按上述 5 维评分输出适配度表格
4. 推荐顺序按总分从高到低排列
