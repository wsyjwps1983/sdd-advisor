#!/usr/bin/env bun

/**
 * Skills Advisor - AI 开发环境配置顾问
 * 
 * 通过多轮对话帮助用户配置最适合的 Skills 组合
 */

import { execSync } from 'child_process';
import { initDialogue, parseInput, getCurrentQuestion, isComplete } from './dialogue';
import { loadStaticCombos, findDynamicSkills, evaluateAndRank } from './evaluator';
import { formatRecommendation } from './formatter';
import type { DialogueState } from './types';

// 主函数
async function main() {
  console.log('🚀 Skills Advisor 启动中...\n');

  // 初始化对话状态
  let state: DialogueState = initDialogue();

  // 打印第一个问题
  console.log(getCurrentQuestion(state.stage));
  console.log('\n---\n');

  // 模拟对话循环（实际使用时由 Claude Code 框架管理）
  while (!isComplete(state)) {
    // 等待用户输入（在实际框架中由消息系统处理）
    const userInput = await promptUser();

    if (!userInput) break;

    // 更新状态
    state = parseInput(userInput, state);

    // 检查是否完成
    if (state.stage === 'generating') {
      console.log('\n⏳ 正在为你生成推荐方案...\n');
      
      // 加载静态库
      const staticCombos = loadStaticCombos();
      
      // 动态检索（根据用户技术栈）
      const query = state.userProfile.techStack?.join(' ') || 'developer tools';
      const dynamicSkills = await findDynamicSkills(query);
      
      // 综合评判
      const ranked = evaluateAndRank(
        state.userProfile as any,
        staticCombos,
        dynamicSkills
      );
      
      // 输出推荐方案
      const output = formatRecommendation(state.userProfile as any, ranked);
      console.log(output);
      
      state.stage = 'complete';
    } else {
      // 打印下一个问题
      console.log('\n---\n');
      console.log(getCurrentQuestion(state.stage));
      console.log('\n---\n');
    }
  }

  console.log('\n✅ 配置完成！如有问题随时再问我。\n');
}

/**
 * 提示用户输入（模拟）
 * 在实际框架中，这由消息系统处理
 */
async function promptUser(): Promise<string> {
  // 这是一个占位实现
  // 实际使用时，输入由 Claude Code 框架提供
  return '';
}

// 导出给框架使用
export {
  initDialogue,
  parseInput,
  getCurrentQuestion,
  isComplete,
  loadStaticCombos,
  findDynamicSkills,
  evaluateAndRank,
  formatRecommendation
};

// 如果直接运行
if (import.meta.main) {
  main().catch(console.error);
}
