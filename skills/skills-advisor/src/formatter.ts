import type { UserProfile, RankedSkill } from './types';

const FORMAT_MAPS = {
  ide: {
    'claude-code': 'Claude Code',
    'cursor': 'Cursor',
    'trae': 'Trae',
    'other': '其他'
  },
  role: {
    'frontend': '前端开发',
    'backend': '后端开发',
    'test': '测试工程师',
    'devops': '运维/DevOps',
    'fullstack': '全栈开发',
    'other': '其他'
  },
  scenario: {
    'new-project': '从 0 开始新项目',
    'legacy-code': '接手老项目',
    'new-feature': '添加新功能',
    'testing': '写测试用例',
    'docs': '生成文档',
    'review': '代码审查/优化',
    'other': '其他'
  }
};

/**
 * 格式化推荐方案输出
 */
export function formatRecommendation(userProfile: UserProfile, skills: RankedSkill[]): string {
  const { ide, role, scenario, techStack } = userProfile;
  
  return `## 🎯 你的 Skills 配置方案

### 你的环境
- **IDE**: ${FORMAT_MAPS.ide[ide] || ide}
- **角色**: ${FORMAT_MAPS.role[role] || role}
- **场景**: ${FORMAT_MAPS.scenario[scenario] || scenario}
- **技术栈**: ${techStack.join(', ')}

---

### 推荐 Skills（${skills.length}个）

${skills.map((s, i) => formatSkill(i + 1, s)).join('')}
### 使用建议

1. **优先安装**: ${skills[0]?.name || '排名第一的技能'}
2. **注意事项**: 安装后仔细阅读每个 Skills 的使用说明
3. **遇到问题**: 可以随时再来问我

---

### 下一步

1. 复制上面的安装命令，在终端运行
2. 按照每个 Skills 的用法说明开始使用
3. 遇到问题可以随时再来问我

祝你开发顺利！🚀
`;
}

function formatSkill(index: number, skill: RankedSkill): string {
  return `#### ${index}. ${skill.name} ${skill.stars}
- **来源**: \`${skill.source}\`
- **安装命令**: \`npx skills add ${skill.source}\`
- **推荐理由**: ${skill.reason}
- **基本用法**: ${skill.usage}
${skill.estimatedTime ? `- **预计耗时**: ${skill.estimatedTime}` : ''}

---

`;
}
