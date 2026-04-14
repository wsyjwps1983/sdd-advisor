# Step 5 增量检索输出模板

## SDD 框架增量（按 GitHub Stars 排序）

> 仅输出 GitHub 有记录的活跃项目，星数取检索时的实时数据。

格式：
```
1. **[工具名]** Stars ⭐ - 一句话定位
   GitHub：https://github.com/xxx
   适用场景：...
```

## 工作流/RAG 平台增量（按 GitHub Stars 排序）

格式：
```
1. **[平台名]** Stars ⭐ - 一句话定位
   GitHub：https://github.com/xxx
   特点：...
   开源版本：✅ / ❌
```

## Skills 增量（find-skills 适配度评分）

见 `references/incremental-search.md` Step 6 评分格式。

---

## 完整输出示例

```markdown
## 🔍 为你找到更多选择

### SDD 框架增量（按 Stars 排序）
1. **Swe-agent** 6.2K ⭐ - 自主代码修复 Agent，Claude/GPT-4 驱动
   GitHub：https://github.com/swe-agent/swe-agent
   适用场景：自动化代码修复、Bug 自动定位

2. **Aider** 18K ⭐ - 终端 AI 编程伴侣，支持多模型
   GitHub：https://github.com/paul-gauthier/aider
   适用场景：命令行重度用户、TDD 工作流

### 工作流/RAG 平台增量（按 Stars 排序）
1. **Embedchain** 14K ⭐ - 轻松构建 RAG 应用，支持多种数据源
   GitHub：https://github.com/embedchain/embedchain
   特点：一行代码搭 RAG，开源版本完整

### Skills 增量（find-skills 适配度评分）
1. **llm-code** 适配度 4.6/5 - 专注代码补全和重构
2. **test-pilot** 适配度 4.1/5 - 自动化测试生成
```
