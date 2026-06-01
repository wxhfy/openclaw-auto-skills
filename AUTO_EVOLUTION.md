---
name: auto-evolution
description: 全自动进化系统 - 自动记录、识别、提取、应用
version: 2.0
author: 小爪
---

# Auto Evolution System - 全自动进化系统

> 完全自动化的操作记录、模式识别、技能提取、行为应用闭环

## 系统架构

```
┌─────────────────────────────────────────────────────────────────┐
│                     Auto Evolution v2.0                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Step 1: 自动记录                                               │
│  ┌─────────────┐                                                │
│  │ 执行操作    │ ──▶ 自动写入 execution-log.jsonl               │
│  │ (Any Action)│                                                │
│  └─────────────┘                                                │
│         │                                                       │
│         ▼                                                       │
│  Step 2: 自动识别                                               │
│  ┌─────────────┐                                                │
│  │ 模式扫描    │ ──▶ 自动检测重复模式，更新 PATTERNS.md         │
│  │ (Pattern)   │                                                │
│  └─────────────┘                                                │
│         │                                                       │
│         ▼                                                       │
│  Step 3: 自动提取                                               │
│  ┌─────────────┐                                                │
│  │ 技能生成    │ ──▶ 自动生成 SKILL.md，更新 skills/            │
│  │ (Extract)   │                                                │
│  └─────────────┘                                                │
│         │                                                       │
│         ▼                                                       │
│  Step 4: 自动应用                                               │
│  ┌─────────────┐                                                │
│  │ 行为优化    │ ──▶ 自动更新行为规则，应用到后续操作            │
│  │ (Apply)     │                                                │
│  └─────────────┘                                                │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## 核心组件

### 1. ActionLogger - 自动操作记录器

**功能**: 自动记录所有执行的操作

**触发方式**:
- Hook 到 exec/write/edit/read 等工具
- 自动捕获操作类型、参数、结果
- 自动生成 pattern_key

**数据格式**:
```json
{
  "timestamp": "2026-04-27T18:15:00+08:00",
  "action": "web_search",
  "pattern_key": "web.search",
  "details": "搜索 Hermes Agent",
  "success": true,
  "duration_ms": 1234,
  "context": {
    "user_request": "帮我了解 Hermes",
    "tools_used": ["web-search"]
  }
}
```

### 2. PatternDetector - 自动模式检测器

**功能**: 实时扫描执行日志，识别重复模式

**检测规则**:
- 同 pattern_key 出现 ≥2 次 → 标记为"观察中"
- 同 pattern_key 出现 ≥3 次 → 标记为"候选"
- 同 pattern_key 出现 ≥5 次 → 标记为"待提取"

**输出**: 自动更新 PATTERNS.md

### 3. SkillGenerator - 自动技能生成器

**功能**: 从模式自动生成可用的 Skill

**生成条件**:
- 模式状态为"待提取"（≥5次）
- 成功率 ≥ 70%
- 包含可复用的操作步骤

**输出**: 自动创建 skills/{name}/SKILL.md

### 4. BehaviorOptimizer - 行为优化器

**功能**: 将提取的技能应用到实际行为中

**应用方式**:
- 更新 AGENTS.md 的操作指引
- 更新 TOOLS.md 的工具使用建议
- 更新 SOUL.md 的行为偏好

---

## 自动化级别

| 阶段 | 级别 1 | 级别 2 | 级别 3 |
|-----|--------|--------|--------|
| 记录 | 手动记录 | 半自动 | **全自动** ✅ |
| 识别 | 手动检查 | 定期扫描 | **实时检测** ✅ |
| 提取 | 人工编写 | 半自动生成 | **自动生成** ✅ |
| 应用 | 人工应用 | 提示用户 | **自动应用** ✅ |

---

## 配置选项

```json
{
  "autoEvolution": {
    "enabled": true,
    "logLevel": "all",           // all | important | errors
    "patternThreshold": 3,        // 模式识别阈值
    "skillThreshold": 5,          // 技能提取阈值
    "minSuccessRate": 0.7,        // 最低成功率
    "autoApply": true,            // 自动应用到行为
    "notifyUser": true            // 通知用户
  }
}
```

---

## 使用方式

### 启动自动进化

```bash
# 在 AGENTS.md 中添加以下规则，让 Agent 自动记录操作
```

### 查看进化状态

```bash
python3 ~/.openclaw/workspace/.procedures/auto_evolution.py status
```

### 手动触发进化

```bash
python3 ~/.openclaw/workspace/.procedures/auto_evolution.py evolve
```

---

## 与 OpenClaw 集成

### Heartbeat 集成

每次 heartbeat 时自动运行:
1. 扫描新操作日志
2. 检测新模式
3. 生成新技能
4. 应用行为优化

### Dreaming 集成

在 Deep Phase 时:
1. 整合短期操作记录
2. 提取高价值模式
3. 沉淀为持久技能
