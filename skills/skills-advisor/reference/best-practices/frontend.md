# 前端开发最佳实践

## 项目结构规范

### 标准目录结构
```
src/
├── components/          # 可复用组件
├── pages/              # 页面组件
├── hooks/              # 自定义 Hooks
├── utils/              # 工具函数
├── types/              # TypeScript 类型定义
├── styles/             # 样式文件
└── tests/              # 测试文件
```

### 组件命名规范
- 使用 PascalCase：`UserProfile.tsx`
- 测试文件：`UserProfile.test.tsx`
- 样式文件：`UserProfile.module.css`

---

## 测试规范

### 单元测试覆盖率要求
- 新代码覆盖率 ≥ 80%
- 核心业务逻辑覆盖率 ≥ 90%

### E2E 测试策略
- 关键用户流程必须有 E2E 测试
- 使用 Playwright 或 Cypress
- 测试数据独立于开发数据

### Mock 数据管理
- 使用 Mock 数据生成器创建测试数据
- Mock 数据版本与 API 版本对应
- 定期更新 Mock 数据

---

## 常用 Skills 使用技巧

### react-best-practices

**最佳使用时机**：
- 新项目初始化时
- 重构老项目时

**常见配置选项**：
```bash
npx skills add vercel-labs/agent-skills@react-best-practices
# 配置项：
# - typescript: true/false
# - testing: jest/vitest
# - styling: css-modules/tailwind/styled-components
```

**问题排查**：
- 如果生成的目录结构不符合团队规范，可以手动调整
- 遇到依赖冲突，检查 package.json 版本

---

### component-test-generator

**支持的测试框架**：
- Jest + React Testing Library
- Vitest + Testing Library
- Cypress Component Testing

**自定义测试模板**：
在 `.skills/test-template.tsx` 中定义模板

**集成 CI/CD**：
```yaml
# GitHub Actions 示例
- name: Run Component Tests
  run: npm test -- --coverage
```

---

## 常见问题 FAQ

### Q: Skills 安装失败怎么办？
A: 检查网络连接，确认 npx 可用，或尝试全局安装 skills CLI

### Q: 多个 Skills 有冲突怎么办？
A: 优先使用高优先级 Skills，查看冲突日志，必要时手动调整配置

### Q: 如何更新已安装的 Skills？
A: 运行 `npx skills update` 更新所有 Skills

---

**文档版本**: v0.1  
**最后更新**: 2026-04-11
