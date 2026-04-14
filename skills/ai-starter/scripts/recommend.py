#!/usr/bin/env python3
"""
AI Starter - 推荐决策引擎
根据用户参数，从 references/ 目录加载知识库，返回推荐配置。

用法：
    python recommend.py --scenario "前端开发" --tech-level "能写代码" --privacy "无所谓"
    python recommend.py --scenario "内容创作" --tech-level "懂一点" --privacy "无所谓"
"""

import argparse
import json
import sys
from typing import Optional

# ─── 输入参数定义 ────────────────────────────────────────────

INPUT_PARAMS = {
    "scenario": {
        "required": True,
        "options": [
            "前端开发", "后端开发", "全栈开发",
            "内容创作", "数据处理",
            "售前支持", "个人效率", "企业自动化"
        ]
    },
    "user_type": {
        "required": True,
        "options": ["个人", "团队"]
    },
    "tech_level": {
        "required": True,
        "options": ["不懂代码", "懂一点", "能写代码", "资深开发者"]
    },
    "privacy": {
        "required": True,
        "options": ["无所谓", "尽量本地", "严格要求私有化"]
    },
    "integration": {
        "required": False,
        "options": [
            "腾讯文档", "企业微信", "腾讯云",
            "阿里云", "钉钉",
            "自有数据库", "浏览器",
            "无特定需求"
        ]
    },
    "os": {
        "required": False,
        "options": ["Windows", "Mac", "跨平台"]
    },
    # 前端专项参数
    "frontend_framework": {
        "required": False,  # 前端场景才必须
        "options": ["Vue", "React", "两者都会", "其他"]
    },
    "cloud_provider": {
        "required": False,
        "options": ["腾讯云", "阿里云", "都不需要", "还没想好"]
    }
}


# ─── IDE 推荐规则 ────────────────────────────────────────────

def recommend_ide(params: dict) -> dict:
    """根据参数返回 IDE 推荐"""
    scenario = params["scenario"]
    tech_level = params["tech_level"]
    privacy = params["privacy"]
    frontend_framework = params.get("frontend_framework")
    cloud_provider = params.get("cloud_provider")

    # 隐私严格限制 → WorkBuddy
    if privacy == "严格要求私有化":
        return {
            "ide": "WorkBuddy（私有部署）",
            "reason": "数据必须本地处理，WorkBuddy 支持私有化部署",
            "warnings": ["功能较云端版本有限"]
        }

    # 完全不懂代码
    if tech_level == "不懂代码":
        if scenario == "内容创作" or scenario == "个人效率":
            return {
                "ide": "WorkBuddy",
                "reason": "零门槛，无需配置，直接出成果",
                "warnings": []
            }
        return {
            "ide": "扣子（Coze）",
            "reason": "零代码 Bot 平台，5 分钟上线，不需要写代码",
            "warnings": []
        }

    # 前端开发
    if scenario == "前端开发":
        if tech_level in ["懂一点", "能写代码", "资深开发者"]:
            if frontend_framework == "Vue":
                return {
                    "ide": "通义灵码 + VS Code（Volar 插件）",
                    "reason": "Vue 生态最完整，通义灵码对国内开发者友好",
                    "warnings": []
                }
            elif frontend_framework == "React":
                return {
                    "ide": "通义灵码 + Cursor",
                    "reason": "React 开发者首选 AI First 编辑器，支持本地模型",
                    "warnings": []
                }
            else:
                return {
                    "ide": "通义灵码 + VS Code",
                    "reason": "通义灵码覆盖主流前端框架，国内开发者友好",
                    "warnings": []
                }

    # 深度开发者 + Agent 开发
    if tech_level == "资深开发者":
        return {
            "ide": "Cursor + Ollama（本地模型）",
            "reason": "完全本地，数据不上云，AI First 编辑器体验最佳",
            "warnings": []
        }

    # 能写代码 + 内容/售前场景
    if scenario in ["内容创作", "售前支持"] and tech_level in ["懂一点", "能写代码"]:
        return {
            "ide": "WorkBuddy + 腾讯文档",
            "reason": "国内用户首选，深度集成腾讯文档生态",
            "warnings": []
        }

    # 企业自动化 + 团队
    if scenario == "企业自动化" and params["user_type"] == "团队":
        if cloud_provider == "腾讯云":
            return {
                "ide": "CodeBuddy（腾讯云）",
                "reason": "深度集成腾讯云资源，适合企业团队协作",
                "warnings": []
            }

    # 默认：能写代码
    return {
        "ide": "通义灵码 / Cursor",
        "reason": "能写代码用户首选，AI 辅助编程效率提升明显",
        "warnings": []
    }


# ─── 框架推荐规则 ────────────────────────────────────────────

def recommend_framework(params: dict) -> dict:
    """根据参数返回开发框架推荐"""
    scenario = params["scenario"]
    tech_level = params["tech_level"]
    privacy = params["privacy"]

    # 非开发场景 → Skills 组合
    if scenario in ["内容创作", "个人效率"]:
        if tech_level in ["不懂代码", "懂一点"]:
            return {
                "framework": "WorkBuddy Skills 组合（无需额外框架）",
                "reason": "Skills 组合已覆盖核心需求，无需额外框架",
                "docs": [],
                "learning_path": ["安装所需 Skills", "按需组合使用", "渐进学习框架"]
            }

    # 售前支持
    if scenario == "售前支持":
        return {
            "framework": "WorkBuddy Skills + pre-sales-engineer-assistant",
            "reason": "售前全流程支持，标书/方案/POC 一站式",
            "docs": ["gpushop install pre-sales-engineer-assistant"],
            "learning_path": [
                "第1步：安装 pre-sales-engineer-assistant + docx",
                "第2步：跑通标书/方案生成流程",
                "第3步：接入腾讯文档/企业微信"
            ]
        }

    # 数据处理
    if scenario == "数据处理":
        if tech_level in ["不懂代码", "懂一点"]:
            return {
                "framework": "WorkBuddy Skills + xlsx + pdf",
                "reason": "数据处理零代码方案，xlsx + pdf 组合覆盖主流场景",
                "docs": ["gpushop install xlsx", "gpushop install pdf"],
                "learning_path": [
                    "第1步：安装 xlsx + pdf Skills",
                    "第2步：跑通 Excel 自动化 + PDF 生成",
                    "第3步：接入 web-access 做数据采集"
                ]
            }
        else:
            return {
                "framework": "Python + LangChain（可选）",
                "reason": "深度数据处理首选 Python，LangChain 提供高级 AI 能力",
                "docs": ["https://python.langchain.com", "https://www.langchain.com"],
                "learning_path": [
                    "第1步：Python 数据处理基础（pandas）",
                    "第2步：LangChain RAG 实现知识库问答",
                    "第3步：接入企业数据库做智能分析"
                ]
            }

    # 前端开发
    if scenario == "前端开发":
        return {
            "framework": "frontend-design + playwright-cli + 可选 SDD 工具",
            "reason": "前端开发首选 Skills 组合，资深用户可加 SDD 工具",
            "docs": [
                "gpushop install frontend-design",
                "gpushop install playwright-cli"
            ],
            "learning_path": [
                "第1步：安装 frontend-design，跑通第一个组件生成",
                "第2步：安装 playwright-cli，跑通 E2E 测试",
                "第3步（可选）：引入 Spec-Kit 或 OpenSpec 规范开发流程"
            ]
        }

    # 企业自动化
    if scenario == "企业自动化":
        if tech_level in ["不懂代码", "懂一点"]:
            return {
                "framework": "WorkBuddy Skills 组合",
                "reason": "企业自动化从 Skills 组合起步，降低门槛",
                "docs": ["gpushop install 腾讯文档", "gpushop install 腾讯ima"],
                "learning_path": [
                    "第1步：安装核心 Skills，梳理自动化需求",
                    "第2步：组合 Skills 实现业务流程",
                    "第3步：引入 Coze 或 Dify 做复杂工作流"
                ]
            }
        elif params.get("cloud_provider") == "腾讯云":
            return {
                "framework": "腾讯云 ADP（Multi-Agent 模式）",
                "reason": "企业级智能体开发，深度集成腾讯云生态",
                "docs": ["https://cloud.tencent.com/product/adp"],
                "learning_path": [
                    "第1步：了解 ADP 三种开发模式（LLM+RAG/Workflow/Multi-Agent）",
                    "第2步：跑通第一个企业 Bot",
                    "第3步：接入企业微信/腾讯文档做生产部署"
                ]
            }
        else:
            return {
                "framework": "Dify（私有化部署）/ Coze",
                "reason": "企业自动化首选 Dify（私有化）或 Coze（快速上线）",
                "docs": ["https://dify.ai", "https://coze.cn"],
                "learning_path": [
                    "第1步：Dify 概述 + Docker 私有部署",
                    "第2步：RAG 知识库配置 + 工作流编排",
                    "第3步：接入企业 API + 生产监控"
                ]
            }

    # 全栈/后端开发
    if scenario in ["全栈开发", "后端开发"]:
        if tech_level == "资深开发者":
            return {
                "framework": "Cursor + SDD 工具（Spec-Kit / Gstack / OpenSpec）",
                "reason": "资深开发者推荐 SDD 规范驱动工具，提升代码质量",
                "docs": [
                    "https://github.com/spec-kit（Spec-Kit）",
                    "https://github.com/garrytan/gstack（Gstack）",
                    "https://github.com/open-spec（OpenSpec）"
                ],
                "learning_path": [
                    "第1步：从 Spec-Kit 开始（GitHub 官方，最完整）",
                    "第2步：Gstack 虚拟工程团队，提升协作效率",
                    "第3步：OpenSpec 做需求对齐和变更追踪"
                ]
            }
        else:
            return {
                "framework": "通义灵码 + Dify",
                "reason": "通义灵码编程提效 + Dify 做 AI 应用层，国内开发者首选",
                "docs": ["https://dify.ai", "https://tongyi.com"],
                "learning_path": [
                    "第1步：通义灵码安装，跑通日常编程辅助",
                    "第2步：Dify 可视化工作流，搭 AI 应用",
                    "第3步：接入企业 API + 私有化部署"
                ]
            }

    # 默认兜底
    return {
        "framework": "WorkBuddy Skills 组合",
        "reason": "Skills 组合覆盖大多数场景，无需额外配置",
        "docs": [],
        "learning_path": ["安装所需 Skills", "按需组合使用"]
    }


# ─── Skills 推荐规则 ─────────────────────────────────────────

SKILLS_BY_SCENARIO = {
    "内容创作": ["ljg-writes", "ljg-card", "ljg-plain"],
    "售前支持": ["pre-sales-engineer-assistant", "ljg-roundtable", "docx"],
    "数据处理": ["xlsx", "pdf", "web-access"],
    "个人效率": ["腾讯文档", "腾讯ima"],
    "前端开发": ["frontend-design", "playwright-cli"],
    "后端开发": ["ljg-paper", "pdf"],
    "全栈开发": ["frontend-design", "pdf", "ljg-paper"],
    "企业自动化": [],  # 按需求组合
}

def recommend_skills(params: dict) -> list:
    """返回 Skills 推荐列表"""
    scenario = params["scenario"]
    skills = SKILLS_BY_SCENARIO.get(scenario, [])

    # 加通用文档 Skills
    if "docx" not in skills and scenario not in ["内容创作", "售前支持"]:
        skills = ["docx"] + skills
    if "pdf" not in skills:
        skills.append("pdf")

    # 前端场景追加对应框架 Skills
    if scenario == "前端开发":
        if "playwright-cli" not in skills:  # 避免重复追加
            skills.append("playwright-cli")
        if "web-access" not in skills:
            skills.append("web-access")  # 按需

    # 企业自动化追加企业工具
    if scenario == "企业自动化":
        skills.extend(["腾讯文档", "腾讯ima"])

    return rank_skills(list(dict.fromkeys(skills)))  # 去重 + 按适配度排序


# ─── MCP 推荐规则 ────────────────────────────────────────────

def recommend_mcp(params: dict) -> list:
    """返回 MCP 服务推荐列表（仅收录已确认的服务）"""
    mcp = []
    integration = params.get("integration", [])
    scenario = params["scenario"]

    # 无特定需求时，按场景推荐基础 MCP
    if not integration or "无特定需求" in integration:
        if scenario == "内容创作":
            mcp.extend(["filesystem"])
        elif scenario in ["前端开发", "后端开发"]:
            mcp.extend(["filesystem", "github"])
        elif scenario == "数据处理":
            mcp.extend(["filesystem", "http-request"])
        return mcp

    # 按集成需求推荐（仅收录已确认的 MCP 服务）
    if "腾讯文档" in integration:
        mcp.extend(["tencent-docs", "tencent-ima"])
    if "浏览器" in integration or scenario == "数据处理":
        mcp.extend(["web-fetch", "browser"])
    # 腾讯云/阿里云/企业微信/数据库 → 提示用户自行确认
    if not mcp:
        mcp = ["filesystem"]

    return list(dict.fromkeys(mcp))


# ─── Step 5：GitHub Trending 增量检索 ──────────────────────────

SDD_ALREADY_RECOMMENDED = {
    "Dify", "Coze", "AutoGen", "LangChain", "CrewAI",
    "Gstack", "Superpowers", "ECC", "OpenSpec", "GSD", "Spec-Kit", "cc-sdd"
}

RAG_ALREADY_RECOMMENDED = {
    "Dify", "Coze", "RAGFlow", "AnythingLLM", "Flowise",
    "FastGPT", "MaxKB", "QAnything"
}


def format_github_result(item: dict, rank: int) -> str:
    """将单条 GitHub 搜索结果格式化为输出字符串"""
    name = item.get("name", "Unknown")
    stars_int = item.get("stars_int") or normalize_stars(item.get("stars", 0))
    stars_str = f"{stars_int:,}" if stars_int else "N/A"
    desc = item.get("description", "暂无描述")
    url = item.get("url", "")
    return f"{rank}. **[{name}]({url})** ⭐{stars_str} — {desc}"


def build_github_trending_url(keywords: str, min_stars: int = 1000) -> str:
    """构造 GitHub Trending 搜索 URL"""
    # 使用 GitHub 高级搜索语法，按 Stars 降序排列
    q = keywords.replace(" ", "+")
    return (
        f"https://github.com/search?q={q}&type=repositories"
        f"&s=stars&order=desc"
    )


# GitHub Trending 检索策略（用 web_search 工具执行，关键词经测试验证）
GITHUB_SEARCH_CONFIG = {
    # SDD 框架检索（按用户需求细分）
    "SDD_基础": {
        "query": "site:github.com \"spec driven\" OR \"SDD\" AI coding assistant",
        "min_stars": 1000,
        "github_trending_keywords": "spec driven development AI coding",
    },
    "SDD_TDD": {
        "query": "site:github.com TDD AI coding assistant stars:>5000",
        "min_stars": 5000,
        "github_trending_keywords": "TDD AI coding assistant",
    },
    "SDD_上下文管理": {
        "query": "site:github.com \"context management\" AI coding stars:>3000",
        "min_stars": 3000,
        "github_trending_keywords": "context management AI coding",
    },
    "SDD_规范文档": {
        "query": "site:github.com \"spec document\" AI developer stars:>2000",
        "min_stars": 2000,
        "github_trending_keywords": "spec document AI developer",
    },
    "SDD_虚拟工程师": {
        "query": "site:github.com \"multi-agent\" coding team \"virtual engineer\" stars:>1000",
        "min_stars": 1000,
        "github_trending_keywords": "multi-agent virtual engineer coding team",
    },
    # 工作流/RAG 平台检索
    "RAG_基础": {
        "query": "site:github.com \"RAG\" \"knowledge base\" workflow agent LLM stars:>5000",
        "min_stars": 5000,
        "github_trending_keywords": "RAG knowledge base workflow agent LLM",
    },
    "RAG_低代码": {
        "query": "site:github.com \"low-code\" LLM workflow automation stars:>3000",
        "min_stars": 3000,
        "github_trending_keywords": "low-code LLM workflow automation",
    },
    "RAG_私有LLM": {
        "query": "site:github.com \"private LLM\" knowledge base RAG stars:>2000",
        "min_stars": 2000,
        "github_trending_keywords": "private LLM knowledge base RAG",
    },
    "RAG_DAG": {
        "query": "site:github.com \"DAG workflow\" AI agent framework stars:>3000",
        "min_stars": 3000,
        "github_trending_keywords": "DAG workflow AI agent framework",
    },
    "RAG_可视化": {
        "query": "site:github.com \"visual workflow\" LLM RAG builder stars:>2000",
        "min_stars": 2000,
        "github_trending_keywords": "visual workflow LLM RAG builder",
    },
}


def normalize_stars(stars_val) -> int:
    """
    将 GitHub Stars 转换为整数。
    支持格式：15200 / "15200" / "15.2K" / "1,500" / "28,500"
    """
    if isinstance(stars_val, int):
        return stars_val
    if isinstance(stars_val, float):
        return int(stars_val)
    s = str(stars_val).strip().upper().replace(",", "")
    if s.endswith("K"):
        return int(float(s[:-1]) * 1000)
    if s.endswith("M"):
        return int(float(s[:-1]) * 1000000)
    try:
        return int(float(s))
    except (ValueError, TypeError):
        return 0


def filter_new_results(raw_results: list, exclude: set, min_stars: int = 1000) -> list:
    """
    过滤掉已推荐工具 + 归一化 Stars 字段。
    输入 raw_results 的 stars 字段可能是整数、浮点或 "15.2K" 格式字符串。
    """
    filtered = []
    for item in raw_results:
        name = item.get("name", "")
        stars_raw = item.get("stars", 0)
        stars_int = normalize_stars(stars_raw)
        # 排除已收录、名称为空、或 Stars 不达标
        if name and name not in exclude and stars_int >= min_stars:
            item["stars_int"] = stars_int  # 注入归一化值供排序用
            filtered.append(item)
    # 按归一化 Stars 降序，取前10
    return sorted(filtered, key=lambda x: x.get("stars_int", 0), reverse=True)[:10]


def incremental_search_github(query: str, exclude: set, min_stars: int = 5000) -> list:
    """
    使用 web_search 工具执行 GitHub 搜索。
    实际工具调用层执行 web_search，返回结果后由 filter_new_results 处理。
    本函数仅记录检索意图和参数，工具层按以下格式调用：

    web_search(query="{query}", max_results=10)

    返回格式预期为 [{"name": "...", "stars": N, "description": "...", "url": "..."}, ...]
    如果 web_search 返回格式不同，需在结果层做适配。
    """
    # 占位：实际由 Agent 在工具层调用 web_search
    return []


def get_incremental_sdd(params: dict) -> list:
    """返回 SDD 框架增量推荐（供 Step 5 调用）。

    Agent 执行流程：
    1. 从 GITHUB_SEARCH_CONFIG 读取所有 5 条 SDD 检索 query
    2. 对每条 query 调用 web_search(query="{query}", max_results=10)
    3. 合并所有结果，去重，过滤已收录
    """
    all_results = []
    sdd_configs = [
        v for k, v in GITHUB_SEARCH_CONFIG.items() if k.startswith("SDD_")
    ]
    for config in sdd_configs:
        raw = incremental_search_github(
            query=config["query"],
            exclude=SDD_ALREADY_RECOMMENDED,
            min_stars=config["min_stars"]
        )
        all_results.extend(raw)
    # 全局去重（按 name）+ 过滤 + 排序
    seen, deduped = set(), []
    for item in all_results:
        if item.get("name") and item["name"] not in seen:
            seen.add(item["name"])
            deduped.append(item)
    return filter_new_results(deduped, SDD_ALREADY_RECOMMENDED, min_stars=1000)


def get_incremental_rag(params: dict) -> list:
    """返回工作流/RAG 平台增量推荐（供 Step 5 调用）。

    Agent 执行流程：
    1. 从 GITHUB_SEARCH_CONFIG 读取所有 5 条 RAG 检索 query
    2. 对每条 query 调用 web_search(query="{query}", max_results=10)
    3. 合并所有结果，去重，过滤已收录
    """
    all_results = []
    rag_configs = [
        v for k, v in GITHUB_SEARCH_CONFIG.items() if k.startswith("RAG_")
    ]
    for config in rag_configs:
        raw = incremental_search_github(
            query=config["query"],
            exclude=RAG_ALREADY_RECOMMENDED,
            min_stars=config["min_stars"]
        )
        all_results.extend(raw)
    seen, deduped = set(), []
    for item in all_results:
        if item.get("name") and item["name"] not in seen:
            seen.add(item["name"])
            deduped.append(item)
    return filter_new_results(deduped, RAG_ALREADY_RECOMMENDED, min_stars=5000)


# ─── Step 6：Skills 适配度评分（5 维评分）────────────────────

SKILLS_SCORE_CATALOG = {
    # 场景匹配、技术栈、上手难度、国内可用、社区活跃 → 5 分制
    "frontend-design":    (5, 4, 3, 5, 4),
    "playwright-cli":      (4, 4, 3, 5, 3),
    "web-access":          (4, 3, 2, 5, 4),
    "pdf":                 (4, 3, 5, 5, 4),
    "docx":                (4, 3, 5, 5, 4),
    "xlsx":                (4, 4, 3, 5, 4),
    "pptx":                (4, 3, 4, 5, 4),
    "ljg-writes":          (5, 3, 3, 5, 4),
    "ljg-card":            (4, 3, 4, 5, 3),
    "ljg-plain":           (4, 3, 4, 5, 3),
    "ljg-paper":           (4, 4, 3, 4, 4),
    "ljg-roundtable":      (4, 3, 4, 5, 3),
    "ljg-travel":          (4, 3, 4, 5, 3),
    "pre-sales-engineer-assistant": (5, 3, 3, 5, 4),
    "FBS-BookWriter":      (4, 3, 2, 5, 3),
    "腾讯文档":            (5, 3, 5, 5, 5),
    "腾讯ima":             (4, 3, 4, 5, 4),
}


def score_skill(skill: str) -> float:
    """计算技能适配度总分（5 分制），返回 float"""
    scores = SKILLS_SCORE_CATALOG.get(skill)
    if not scores:
        return 0.0
    return round(sum(scores) / len(scores), 1)


def rank_skills(skills: list) -> list:
    """按适配度分数降序排列 Skills"""
    return sorted(skills, key=score_skill, reverse=True)


# ─── 主入口 ──────────────────────────────────────────────────

def generate_recommendation(params: dict) -> dict:
    """生成完整推荐方案"""
    ide_result = recommend_ide(params)
    fw_result = recommend_framework(params)
    skills_list = recommend_skills(params)
    mcp_list = recommend_mcp(params)

    # 隐私兜底
    warnings = []
    if params["privacy"] == "严格要求私有化":
        mcp_list = [m for m in mcp_list if m in ["filesystem", "tencent-docs"]]
        warnings.append("已过滤所有云端方案，数据严格本地处理")

    # 组装输出
    return {
        "recommendation": {
            "ide": ide_result,
            "framework": fw_result,
            "skills": [
                {
                    "name": s,
                    "install": f"gpushop install {s}"
                }
                for s in skills_list
            ],
            "mcp": mcp_list,
            "warnings": warnings + ide_result.get("warnings", [])
        },
        "params_used": params,
        "next_steps": [
            f"1. 安装 IDE：{ide_result['ide']}",
            f"2. 安装 Skills：{' '.join(f'`{s}`' for s in skills_list)}",
            "3. 阅读文档，开始第一个任务"
        ]
    }


def main():
    parser = argparse.ArgumentParser(description="AI Starter 推荐引擎")
    parser.add_argument("--scenario", required=True)
    parser.add_argument("--user-type", dest="user_type", required=True)
    parser.add_argument("--tech-level", dest="tech_level", required=True)
    parser.add_argument("--privacy", required=True)
    parser.add_argument("--integration", dest="integration", nargs="*")
    parser.add_argument("--os")
    parser.add_argument("--frontend-framework", dest="frontend_framework")
    parser.add_argument("--cloud-provider", dest="cloud_provider")
    args = parser.parse_args()

    params = {k: v for k, v in vars(args).items() if v is not None}

    try:
        result = generate_recommendation(params)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except ValueError as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False))
        sys.exit(1)


if __name__ == "__main__":
    main()
