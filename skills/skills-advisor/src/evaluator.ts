import { execSync } from 'child_process';
import * as fs from 'fs';
import * as path from 'path';
import type { UserProfile, SkillCombo, RankedSkill, ComboSkill, DynamicSkill } from './types';

// 获取当前文件所在目录
const __dirname = path.dirname(new URL(import.meta.url).pathname);
const SKILLS_DIR = path.resolve(__dirname, '..');
const REFERENCE_DIR = path.join(SKILLS_DIR, 'reference');

// 加载配置文件
let config: any = {};
try {
  const configPath = path.join(REFERENCE_DIR, 'config.json');
  config = JSON.parse(fs.readFileSync(configPath, 'utf-8'));
} catch (error) {
  console.warn('[evaluator] 使用默认配置');
  config = {
    scoringWeights: { roleMatch: 0.30, scenarioMatch: 0.25, techMatch: 0.25, popularity: 0.10, freshness: 0.10 },
    starThresholds: { fiveStars: 0.90, fourStars: 0.75, threeStars: 0.60, twoStars: 0.40 },
    maxRecommendations: 7,
    popularityThresholds: { high: 10000, medium: 1000, low: 100 },
    popularityScores: { high: 1.0, medium: 0.8, low: 0.6, default: 0.4 }
  };
}

/**
 * 加载静态技能组合库
 * 读取 reference/combos/*.json 文件
 */
export function loadStaticCombos(): SkillCombo[] {
  const combosDir = path.join(REFERENCE_DIR, 'combos');
  const combos: SkillCombo[] = [];

  try {
    const files = fs.readdirSync(combosDir);
    for (const file of files) {
      if (file.endsWith('.json')) {
        const filePath = path.join(combosDir, file);
        const content = fs.readFileSync(filePath, 'utf-8');
        combos.push(JSON.parse(content));
      }
    }
  } catch (error) {
    console.error('[evaluator] 加载静态库失败:', error);
  }

  return combos;
}

/**
 * 动态检索 skills（带容错处理）
 */
export async function findDynamicSkills(query: string): Promise<DynamicSkill[]> {
  try {
    const output = execSync(`npx skills find ${query}`, { 
      encoding: 'utf-8',
      stdio: ['pipe', 'pipe', 'pipe'],
      timeout: 10000 // 10 秒超时
    });
    return parseSkillsOutput(output);
  } catch (error) {
    console.warn('[evaluator] 动态检索失败，使用静态库:', (error as Error).message);
    return []; // 降级：返回空数组，仅使用静态库
  }
}

/**
 * 解析 skills find 输出
 */
function parseSkillsOutput(output: string): DynamicSkill[] {
  const skills: DynamicSkill[] = [];
  const lines = output.split('\n');

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    // 匹配技能行：[38;5;145mowner/repo@skill[0m [36m123 installs[0m
    const skillMatch = line.match(/owner\/repo@skill|(\S+\/\S+@\S+)/);
    if (skillMatch) {
      const source = skillMatch[1] || skillMatch[0];
      const installsMatch = lines[i]?.match(/(\d+(?:\.\d+)?[KMB]?)\s*installs/i);
      
      skills.push({
        name: source.split('@')[1] || source,
        source: source,
        installs: parseInstallCount(installsMatch?.[1] || '0'),
        description: ''
      });
    }
  }

  return skills;
}

/**
 * 解析安装数量
 */
function parseInstallCount(countStr: string): number {
  const str = countStr.toLowerCase();
  if (str.includes('k')) return parseFloat(str) * 1000;
  if (str.includes('m')) return parseFloat(str) * 1000000;
  return parseFloat(str) || 0;
}

/**
 * 综合评判引擎
 */
export function evaluateAndRank(
  userProfile: UserProfile,
  staticCombos: SkillCombo[],
  dynamicSkills: DynamicSkill[]
): RankedSkill[] {
  // 1. 静态库匹配
  const matchedCombos = matchCombos(userProfile, staticCombos);
  
  // 2. 提取静态库中的技能
  const staticSkills: ComboSkill[] = [];
  for (const combo of matchedCombos) {
    staticSkills.push(...combo.skills);
  }

  // 3. 合并动态检索的技能
  const allSkills = mergeSkills(staticSkills, dynamicSkills);

  // 4. 综合评分
  const ranked = allSkills.map(skill => ({
    ...skill,
    score: calculateScore(skill, userProfile),
    stars: ''
  }));

  // 5. 排序
  ranked.sort((a, b) => b.score - a.score);

  // 6. 添加星级
  for (const skill of ranked) {
    skill.stars = scoreToStars(skill.score);
  }

  // 7. 去重（保留前 N 个，N 由配置文件定义）
  const maxRecs = config.maxRecommendations || 7;
  const unique = deduplicateSkills(ranked.slice(0, maxRecs));

  return unique;
}

/**
 * 匹配技能组合
 */
function matchCombos(userProfile: UserProfile, combos: SkillCombo[]): SkillCombo[] {
  return combos.filter(combo => {
    const roleMatch = combo.matchRules.role.includes(userProfile.role) ||
                      combo.matchRules.role.includes('all');
    
    const scenarioMatch = combo.matchRules.scenario.includes(userProfile.scenario) ||
                          combo.matchRules.scenario.includes('all');
    
    const techMatch = !combo.matchRules.techStack ||
                      combo.matchRules.techStack.some(tech =>
                        userProfile.techStack.some(userTech =>
                          userTech.toLowerCase().includes(tech.toLowerCase())
                        )
                      );

    return roleMatch && scenarioMatch && techMatch;
  });
}

/**
 * 合并静态和动态技能
 */
function mergeSkills(staticSkills: ComboSkill[], dynamicSkills: DynamicSkill[]): ComboSkill[] {
  const skillMap = new Map<string, ComboSkill>();

  // 先添加静态技能
  for (const skill of staticSkills) {
    skillMap.set(skill.source, { ...skill });
  }

  // 添加动态技能（如果静态库没有）
  for (const skill of dynamicSkills) {
    if (!skillMap.has(skill.source)) {
      skillMap.set(skill.source, {
        id: skill.name,
        name: skill.name,
        source: skill.source,
        reason: skill.description || '动态检索到的相关技能',
        usage: '参考技能文档',
        priority: 99,
        estimatedTime: '未知'
      });
    }
  }

  return Array.from(skillMap.values());
}

/**
 * 计算综合得分（使用配置文件中的权重）
 */
function calculateScore(skill: ComboSkill | DynamicSkill, userProfile: UserProfile): number {
  const weights = config.scoringWeights || config.scoringWeights;
  
  // 角色匹配度
  const roleScore = 0.8;
  
  // 场景匹配度
  const scenarioScore = 0.8;
  
  // 技术栈匹配度
  const techScore = calculateTechMatch(skill, userProfile.techStack);
  
  // 技能热度
  const popularityScore = normalizePopularity((skill as DynamicSkill).installs || 100);
  
  // 技能新鲜度
  const freshnessScore = 0.7;

  return (
    roleScore * weights.roleMatch +
    scenarioScore * weights.scenarioMatch +
    techScore * weights.techMatch +
    popularityScore * weights.popularity +
    freshnessScore * weights.freshness
  );
}

/**
 * 计算技术栈匹配度
 */
function calculateTechMatch(skill: ComboSkill | DynamicSkill, userTechStack: string[]): number {
  // 简单实现：如果技能名包含用户技术栈关键词，则匹配
  const skillName = skill.name.toLowerCase();
  const matches = userTechStack.filter(tech => 
    skillName.includes(tech.toLowerCase())
  );
  
  if (matches.length === 0) return 0.5; // 中等匹配
  return Math.min(1.0, 0.5 + matches.length * 0.25);
}

/**
 * 归一化热度分数（使用配置文件中的阈值）
 */
function normalizePopularity(installs: number): number {
  const thresholds = config.popularityThresholds;
  const scores = config.popularityScores;
  
  if (installs >= thresholds.high) return scores.high;
  if (installs >= thresholds.medium) return scores.medium;
  if (installs >= thresholds.low) return scores.low;
  return scores.default;
}

/**
 * 分数转星级（使用配置文件中的阈值）
 */
export function scoreToStars(score: number): string {
  const t = config.starThresholds;
  if (score >= t.fiveStars) return '⭐⭐⭐⭐⭐';
  if (score >= t.fourStars) return '⭐⭐⭐⭐';
  if (score >= t.threeStars) return '⭐⭐⭐';
  if (score >= t.twoStars) return '⭐⭐';
  return '⭐';
}

/**
 * 去重技能
 */
function deduplicateSkills(skills: RankedSkill[]): RankedSkill[] {
  const seen = new Set<string>();
  return skills.filter(skill => {
    if (seen.has(skill.source)) return false;
    seen.add(skill.source);
    return true;
  });
}
