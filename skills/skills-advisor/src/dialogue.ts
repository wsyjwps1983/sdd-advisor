import type { DialogueState, DialogueStage, UserProfile } from './types';

/**
 * 初始化对话状态
 */
export function initDialogue(): DialogueState {
  return {
    stage: 'collecting-ide',
    userProfile: {}
  };
}

/**
 * 获取当前阶段的问题
 * 每轮聚焦一类问题，逐步收集用户信息
 */
export function getCurrentQuestion(stage: DialogueStage): string {
  const questions: Record<DialogueStage, string> = {
    'collecting-ide': `你好！我是 Skills Advisor，帮你配置最适合的 AI 开发环境。

首先，请问你用什么 IDE？
- Claude Code
- Cursor
- Trae
- 其他（请说明）`,

    'collecting-role': `好的，了解了。接下来两个问题：

1. 你的主要角色是？
   - 前端开发
   - 后端开发
   - 测试工程师
   - 运维/DevOps
   - 全栈开发
   - 其他（请说明）

2. 你主要用什么技术栈？
   （比如：React + TypeScript、Vue3、Go 微服务、Python 数据分析...）`,

    'collecting-scenario': `明白了。最后两个问题：

1. 你当前的主要任务是？
   - 从 0 开始新项目
   - 接手老项目
   - 添加新功能
   - 写测试用例
   - 生成文档
   - 代码审查/优化
   - 其他（请说明）

2. 有没有特定需求或关注点？
   （比如：性能优化、安全合规、团队协作、快速上线...）`,

    'generating': '正在为你生成推荐方案...',
    'complete': '配置方案已生成，如有问题随时再问我！'
  };

  return questions[stage] || '你好！我是 Skills Advisor，有什么可以帮你？';
}

/**
 * 解析用户输入，更新状态
 */
export function parseInput(
  input: string,
  currentState: DialogueState
): DialogueState {
  const newState = { ...currentState };
  const profile = { ...currentState.userProfile };

  const parsers: Record<DialogueStage, () => void> = {
    'collecting-ide': () => {
      profile.ide = parseIDE(input);
      profile.ideNote = input.includes('其他') ? extractNote(input) : undefined;
      newState.stage = 'collecting-role';
    },
    'collecting-role': () => {
      const roleInfo = parseRole(input);
      profile.role = roleInfo.role;
      profile.roleNote = roleInfo.note;
      profile.techStack = parseTechStack(input);
      newState.stage = 'collecting-scenario';
    },
    'collecting-scenario': () => {
      const scenarioInfo = parseScenario(input);
      profile.scenario = scenarioInfo.scenario;
      profile.scenarioNote = scenarioInfo.note;
      profile.requirements = parseRequirements(input);
      newState.stage = 'generating';
    },
    'generating': () => {},
    'complete': () => {}
  };

  parsers[currentState.stage]?.();
  newState.userProfile = profile;
  return newState;
}

// ============ 解析函数 ============

const IDE_MAP: Record<string, string> = {
  'claude': 'claude-code',
  'cursor': 'cursor',
  'trae': 'trae'
};

const ROLE_KEYWORDS: Record<string, string> = {
  '前端': 'frontend',
  '后端': 'backend',
  '测试': 'test',
  '运维': 'devops',
  'devops': 'devops',
  '全栈': 'fullstack'
};

const SCENARIO_KEYWORDS: Record<string, string> = {
  '新项': 'new-project',
  '从 0': 'new-project',
  '老项': 'legacy-code',
  '接手': 'legacy-code',
  '新功能': 'new-feature',
  '添加': 'new-feature',
  '测试': 'testing',
  '文档': 'docs',
  '审查': 'review',
  '优化': 'review',
  'review': 'review'
};

const KNOWN_TECHS = [
  'react', 'vue', 'angular', 'svelte', 'typescript', 'javascript',
  'python', 'go', 'java', 'rust', 'node', 'nodejs',
  'django', 'flask', 'fastapi', 'spring', 'gin', 'echo',
  'docker', 'kubernetes', 'k8s', 'aws', 'azure', 'gcp',
  'mysql', 'postgres', 'mongodb', 'redis',
  'jest', 'vitest', 'playwright', 'cypress'
];

function parseIDE(input: string): string {
  const lower = input.toLowerCase();
  for (const [key, value] of Object.entries(IDE_MAP)) {
    if (lower.includes(key)) return value;
  }
  return 'other';
}

function parseRole(input: string): { role: string; note?: string } {
  const lower = input.toLowerCase();
  for (const [key, value] of Object.entries(ROLE_KEYWORDS)) {
    if (lower.includes(key.toLowerCase())) {
      return { role: value, note: input.includes('其他') ? extractNote(input) : undefined };
    }
  }
  return { role: 'other', note: input };
}

function parseTechStack(input: string): string[] {
  const lower = input.toLowerCase();
  const matched = KNOWN_TECHS.filter(tech => lower.includes(tech));
  return matched.length > 0 ? matched : input.split(/[,，;；\s]+/).filter(t => t.length > 0);
}

function parseScenario(input: string): { scenario: string; note?: string } {
  const lower = input.toLowerCase();
  for (const [key, value] of Object.entries(SCENARIO_KEYWORDS)) {
    if (lower.includes(key.toLowerCase())) {
      return { scenario: value, note: input.includes('其他') ? extractNote(input) : undefined };
    }
  }
  return { scenario: 'new-project', note: input };
}

function parseRequirements(input: string): string[] {
  const known = ['性能', '安全', '团队', '协作', '快速', '上线', '合规', '稳定', '可维护', '可扩展', '文档', '测试'];
  const matched = known.filter(req => input.includes(req));
  return matched.length > 0 ? matched : ['通用'];
}

function extractNote(input: string): string {
  const match = input.match(/[（(](.+?)[）)]/);
  return match ? match[1] : input;
}

export function isComplete(state: DialogueState): boolean {
  return state.stage === 'complete' || state.stage === 'generating';
}
