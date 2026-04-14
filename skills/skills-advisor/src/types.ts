// 用户画像
export interface UserProfile {
  ide: string;
  ideNote?: string;
  role: string;
  roleNote?: string;
  techStack: string[];
  scenario: string;
  scenarioNote?: string;
  requirements: string[];
}

// 对话阶段
export type DialogueStage = 
  | 'collecting-ide' 
  | 'collecting-role' 
  | 'collecting-scenario' 
  | 'generating'
  | 'complete';

// 对话状态
export interface DialogueState {
  stage: DialogueStage;
  userProfile: Partial<UserProfile>;
}

// 技能组合（静态库）
export interface SkillCombo {
  id: string;
  name: string;
  description: string;
  matchRules: MatchRules;
  skills: ComboSkill[];
  notes?: string;
  estimatedTime?: string;
  difficulty?: string;
}

export interface MatchRules {
  role: string[];
  scenario: string[];
  techStack?: string[];
}

export interface ComboSkill {
  id: string;
  name: string;
  source: string;
  reason: string;
  usage: string;
  priority: number;
  category?: string;
  estimatedTime?: string;
}

// 动态检索的技能
export interface DynamicSkill {
  name: string;
  source: string;
  installs?: number;
  lastUpdated?: string;
  description?: string;
}

// 排序后的技能（带评分）
export interface RankedSkill {
  id: string;
  name: string;
  source: string;
  reason: string;
  usage: string;
  priority: number;
  score: number;
  stars: string;
  category?: string;
  estimatedTime?: string;
}

// 角色定义
export interface RoleDefinition {
  id: string;
  name: string;
  description: string;
  commonTechStacks: string[];
  commonScenarios: string[];
  defaultCombos: string[];
}
