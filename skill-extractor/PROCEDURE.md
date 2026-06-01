---
name: skill-extractor
description: 自动从程序性记忆和执行日志中提取可复用技能
triggers:
  - 检测到重复操作模式
  - 程序使用次数达到阈值
  - 用户请求"创建技能"
---

# Skill Extractor - 技能提取器

> 自动分析操作模式，生成可复用的 OpenClaw Skill

## 工作原理

```
执行日志 → 模式识别 → 候选筛选 → 技能生成 → 人工确认
    ↓
PATTERNS.md
    ↓
skills/{skill-name}/SKILL.md
```

## 提取规则

### 阈值规则

| 条件 | 阈值 | 动作 |
|-----|------|------|
| 同类操作出现 | ≥3 次 | 标记为候选 |
| 操作成功率 | ≥80% | 推荐提取 |
| 用户明确请求 | 1 次 | 立即提取 |

### 候选来源

1. **执行日志** - `.procedures/.execution-log.jsonl`
2. **程序性记忆** - `.procedures/*/PROCEDURE.md`
3. **学习记录** - `.learnings/LEARNINGS.md`
4. **用户请求** - "记住这个"、"创建技能"

## 提取流程

### Step 1: 扫描执行日志

```bash
# 扫描执行日志中的模式
cat .procedures/.execution-log.jsonl | jq -r '.pattern_key' | sort | uniq -c
```

### Step 2: 识别重复模式

寻找满足以下条件的操作：
- pattern_key 相同
- success: true
- 出现次数 ≥ 3

### Step 3: 生成技能草案

```markdown
---
name: {skill-name}
description: {从操作中提取的描述}
---

# {Skill Title}

## When to Use
{触发条件}

## How to Use
{使用方法}

## Examples
{示例}
```

### Step 4: 人工确认

技能草案生成后，询问用户是否确认创建。

## 测试方法

```bash
# 模拟执行日志
echo '{"timestamp":"2026-04-27T10:00:00+08:00","action":"search_web","pattern_key":"web.search","success":true}' >> .procedures/.execution-log.jsonl
echo '{"timestamp":"2026-04-27T11:00:00+08:00","action":"search_web","pattern_key":"web.search","success":true}' >> .procedures/.execution-log.jsonl
echo '{"timestamp":"2026-04-27T12:00:00+08:00","action":"search_web","pattern_key":"web.search","success":true}' >> .procedures/.execution-log.jsonl

# 运行提取器
python scripts/extract_skills.py
```

## 与现有系统集成

- **Dreaming**: Deep Phase 可以触发技能提取
- **Heartbeat**: 定期检查是否有新技能候选
- **EVOLUTION**: 记录技能创建到进化日志
