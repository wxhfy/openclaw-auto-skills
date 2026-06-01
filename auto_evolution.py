#!/usr/bin/env python3
"""
Auto Evolution System v2.0
全自动进化系统 - 自动记录、识别、提取、应用

用法:
    python3 auto_evolution.py log <action> <details> [success]
    python3 auto_evolution.py scan
    python3 auto_evolution.py extract
    python3 auto_evolution.py apply
    python3 auto_evolution.py status
    python3 auto_evolution.py evolve
"""

import json
import os
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
import re

class AutoEvolution:
    def __init__(self, workspace_path: str = None):
        self.workspace = Path(workspace_path or os.path.expanduser("~/.openclaw/workspace"))
        self.log_file = self.workspace / ".procedures" / ".execution-log.jsonl"
        self.patterns_file = self.workspace / ".learnings" / "PATTERNS.md"
        self.evolution_log = self.workspace / ".learnings" / "EVOLUTION_LOG.md"
        self.skills_dir = self.workspace / "skills"
        self.agents_md = self.workspace / "AGENTS.md"
        self.tools_md = self.workspace / "TOOLS.md"
        self.soul_md = self.workspace / "SOUL.md"
        
        # 阈值配置
        self.pattern_threshold = 3
        self.skill_threshold = 5
        self.min_success_rate = 0.7
        
    def _generate_pattern_key(self, action: str) -> str:
        """自动生成 pattern_key"""
        # 将 action 转换为标准的 pattern_key
        key = action.lower().replace(' ', '.').replace('_', '.')
        # 简化常见模式
        key = re.sub(r'\.+', '.', key)
        return key
    
    def log_action(self, action: str, details: str, success: bool = True, context: dict = None):
        """Step 1: 自动记录操作"""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "action": action,
            "pattern_key": self._generate_pattern_key(action),
            "details": details,
            "success": success,
            "duration_ms": 0,  # 可以扩展
            "context": context or {}
        }
        
        # 追加到日志文件
        with open(self.log_file, 'a') as f:
            f.write(json.dumps(entry, ensure_ascii=False) + '\n')
        
        print(f"📝 已记录操作: {action} ({'成功' if success else '失败'})")
        
        # 自动触发模式扫描
        self._auto_scan_patterns()
        
    def _auto_scan_patterns(self):
        """Step 2: 自动扫描模式"""
        patterns = Counter()
        success_count = defaultdict(int)
        total_count = defaultdict(int)
        
        if not self.log_file.exists():
            return
            
        with open(self.log_file, 'r') as f:
            for line in f:
                try:
                    entry = json.loads(line.strip())
                    pk = entry.get('pattern_key', 'unknown')
                    total_count[pk] += 1
                    if entry.get('success'):
                        patterns[pk] += 1
                        success_count[pk] += 1
                except:
                    continue
        
        # 检查是否有新达到阈值的模式
        for pk, count in patterns.items():
            if count >= self.pattern_threshold:
                self._update_pattern_file(pk, count, total_count[pk], success_count[pk])
    
    def _update_pattern_file(self, pattern_key: str, success_count: int, total_count: int, recent_count: int):
        """更新 PATTERNS.md"""
        existing = ""
        if self.patterns_file.exists():
            with open(self.patterns_file, 'r') as f:
                existing = f.read()
        
        # 检查是否已存在
        if f"[PAT-{pattern_key.replace('.', '-')}]" in existing:
            return
        
        success_rate = success_count / total_count if total_count > 0 else 0
        status = "待提取" if success_count >= self.skill_threshold else "候选"
        
        entry = f"""
## [PAT-{pattern_key.replace('.', '-')}] {pattern_key}

**Pattern-Key**: {pattern_key}
**Type**: best_practice
**First Seen**: {datetime.now().strftime('%Y-%m-%d')}
**Last Seen**: {datetime.now().strftime('%Y-%m-%d')}
**Recurrence Count**: {success_count}
**Success Rate**: {success_rate:.1%}
**Related Entries**: execution-log

### Pattern Description
检测到 {success_count} 次成功的 {pattern_key} 操作，成功率 {success_rate:.1%}

### Status
- [x] 候选 (recurrence >= {self.pattern_threshold})
- {'[x]' if success_count >= self.skill_threshold else '[ ]'} 待提取 (recurrence >= {self.skill_threshold})
- [ ] 已提取 (已创建 skill)

---
"""
        with open(self.patterns_file, 'a') as f:
            f.write(entry)
        
        print(f"🔍 发现新模式: {pattern_key} ({success_count}次, {success_rate:.0%}成功率)")
        
        # 自动触发技能提取
        if success_count >= self.skill_threshold and success_rate >= self.min_success_rate:
            self._auto_extract_skill(pattern_key, success_count, success_rate)
    
    def _auto_extract_skill(self, pattern_key: str, count: int, success_rate: float):
        """Step 3: 自动提取技能"""
        skill_name = pattern_key.replace('.', '-')
        skill_dir = self.skills_dir / skill_name
        
        # 创建技能目录
        skill_dir.mkdir(parents=True, exist_ok=True)
        
        # 生成 SKILL.md
        skill_content = f"""---
name: {skill_name}
description: 自动提取的技能 - {pattern_key} 操作（{count}次成功执行，{success_rate:.0%}成功率）
auto_generated: true
extracted_at: {datetime.now().isoformat()}
---

# {skill_name.replace('-', ' ').title()}

> 🤖 此技能由自动进化系统生成

## When to Use

当需要执行 {pattern_key} 相关操作时自动触发。

## How to Use

此技能会自动应用到相关操作中。

## Statistics

- **Success Count**: {count}
- **Success Rate**: {success_rate:.1%}
- **Pattern Key**: {pattern_key}
- **Auto Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Evolution History

| Date | Action | Result |
|------|--------|--------|
| {datetime.now().strftime('%Y-%m-%d')} | 自动提取 | 成功 |

---

*此技能由小爪自动进化系统生成，会根据使用情况持续优化*
"""
        
        skill_file = skill_dir / "SKILL.md"
        with open(skill_file, 'w') as f:
            f.write(skill_content)
        
        print(f"⭐ 自动创建技能: {skill_name}")
        
        # 记录到进化日志
        self._log_evolution("skill_extracted", f"自动提取技能 {skill_name}", {
            "pattern_key": pattern_key,
            "count": count,
            "success_rate": success_rate
        })
        
        # 自动应用到行为
        self._auto_apply_behavior(skill_name, pattern_key)
    
    def _auto_apply_behavior(self, skill_name: str, pattern_key: str):
        """Step 4: 自动应用到行为"""
        # 读取 AGENTS.md
        agents_content = ""
        if self.agents_md.exists():
            with open(self.agents_md, 'r') as f:
                agents_content = f.read()
        
        # 检查是否已添加
        if f"## 🤖 自动优化技能" in agents_content:
            # 追加到现有部分
            new_entry = f"\n- **{skill_name}**: {pattern_key} 操作已优化（自动应用）"
            agents_content = agents_content.replace(
                "## 🤖 自动优化技能",
                f"## 🤖 自动优化技能\n{new_entry}"
            )
        else:
            # 添加新的优化部分
            new_section = f"""

## 🤖 自动优化技能

> 以下技能由自动进化系统生成并应用

- **{skill_name}**: {pattern_key} 操作已优化（自动应用）

*自动更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M')}*
"""
            agents_content += new_section
        
        with open(self.agents_md, 'w') as f:
            f.write(agents_content)
        
        print(f"✅ 已应用到行为: {skill_name}")
        
        # 记录到进化日志
        self._log_evolution("behavior_applied", f"自动应用技能 {skill_name} 到行为", {
            "skill_name": skill_name,
            "pattern_key": pattern_key
        })
    
    def _log_evolution(self, action_type: str, description: str, metadata: dict = None):
        """记录到进化日志"""
        entry = f"""
### [EVO-{datetime.now().strftime('%Y%m%d-%H%M%S')}] {action_type}

**Timestamp**: {datetime.now().isoformat()}
**Trigger**: 自动进化系统
**Action**: {description}
**Metadata**: {json.dumps(metadata or {}, ensure_ascii=False)}

---
"""
        with open(self.evolution_log, 'a') as f:
            f.write(entry)
    
    def scan(self):
        """手动触发模式扫描"""
        print("🔍 扫描执行日志...")
        self._auto_scan_patterns()
        print("✅ 扫描完成")
    
    def status(self):
        """显示进化系统状态"""
        print("🦞 小爪自动进化系统 v2.0")
        print("=" * 50)
        
        # 统计执行日志
        if self.log_file.exists():
            with open(self.log_file, 'r') as f:
                lines = f.readlines()
            print(f"📊 执行日志: {len(lines)} 条记录")
            
            # 统计模式
            patterns = Counter()
            for line in lines:
                try:
                    entry = json.loads(line.strip())
                    if entry.get('success'):
                        patterns[entry.get('pattern_key', 'unknown')] += 1
                except:
                    continue
            
            print(f"📈 识别模式: {len(patterns)} 个")
            for pk, count in patterns.most_common(5):
                status = "⭐ 待提取" if count >= self.skill_threshold else "🔍 候选" if count >= self.pattern_threshold else "📝 观察"
                print(f"   {status} {pk}: {count}次")
        else:
            print("📊 执行日志: 无")
        
        # 统计技能
        if self.skills_dir.exists():
            skills = list(self.skills_dir.glob("*/SKILL.md"))
            auto_skills = [s for s in skills if 'auto_generated' in s.read_text()]
            print(f"⭐ 自动生成技能: {len(auto_skills)} 个")
        
        print("=" * 50)
    
    def evolve(self):
        """手动触发完整进化流程"""
        print("🧬 启动完整进化流程...")
        print()
        
        # Step 1: 已有日志
        print("Step 1: 检查执行日志...", end=" ")
        if not self.log_file.exists():
            print("无日志")
            return
        print("✅")
        
        # Step 2: 完整扫描并更新模式
        print("Step 2: 扫描模式并更新...")
        self._full_scan_and_update()
        print()
        print("🎉 进化流程完成！")
    
    def _full_scan_and_update(self):
        """完整扫描并更新所有模式"""
        patterns = Counter()
        success_count = defaultdict(int)
        total_count = defaultdict(int)
        
        if not self.log_file.exists():
            return
            
        with open(self.log_file, 'r') as f:
            for line in f:
                try:
                    entry = json.loads(line.strip())
                    pk = entry.get('pattern_key', 'unknown')
                    total_count[pk] += 1
                    if entry.get('success'):
                        patterns[pk] += 1
                        success_count[pk] += 1
                except:
                    continue
        
        # 处理所有达到阈值的模式
        for pk, count in sorted(patterns.items(), key=lambda x: -x[1]):
            success_rate = count / total_count[pk] if total_count[pk] > 0 else 0
            
            if count >= self.skill_threshold:
                # 达到技能提取阈值
                if success_rate >= self.min_success_rate:
                    # 检查技能是否已存在
                    skill_dir = self.skills_dir / pk.replace('.', '-')
                    if not skill_dir.exists():
                        print(f"   ⭐ {pk}: {count}次, {success_rate:.0%}成功率 → 自动提取技能")
                        self._auto_extract_skill(pk, count, success_rate)
                    else:
                        print(f"   ✅ {pk}: 已有技能")
            elif count >= self.pattern_threshold:
                print(f"   🔍 {pk}: {count}次, {success_rate:.0%}成功率 → 候选模式")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    
    system = AutoEvolution()
    command = sys.argv[1]
    
    if command == "log":
        if len(sys.argv) < 4:
            print("用法: python3 auto_evolution.py log <action> <details> [success]")
            return
        action = sys.argv[2]
        details = sys.argv[3]
        success = sys.argv[4].lower() == 'true' if len(sys.argv) > 4 else True
        system.log_action(action, details, success)
    
    elif command == "scan":
        system.scan()
    
    elif command == "extract":
        print("⏳ 技能提取已集成到自动流程中")
    
    elif command == "apply":
        print("⏳ 行为应用已集成到自动流程中")
    
    elif command == "status":
        system.status()
    
    elif command == "evolve":
        system.evolve()
    
    else:
        print(f"未知命令: {command}")
        print(__doc__)


if __name__ == "__main__":
    main()
