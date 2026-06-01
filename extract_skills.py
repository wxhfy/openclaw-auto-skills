#!/usr/bin/env python3
"""
Skill Extractor - 从执行日志中自动提取技能

用法:
    python extract_skills.py [--apply]
"""

import json
import os
from collections import Counter
from datetime import datetime
from pathlib import Path

class SkillExtractor:
    def __init__(self, workspace_path: str = None):
        self.workspace = Path(workspace_path or os.path.expanduser("~/.openclaw/workspace"))
        self.log_file = self.workspace / ".procedures" / ".execution-log.jsonl"
        self.patterns_file = self.workspace / ".learnings" / "PATTERNS.md"
        self.skills_dir = self.workspace / "skills"
        
    def scan_logs(self) -> dict:
        """扫描执行日志，识别重复模式"""
        patterns = Counter()
        
        if not self.log_file.exists():
            print("📭 执行日志为空，暂无数据")
            return {}
            
        with open(self.log_file, 'r') as f:
            for line in f:
                try:
                    entry = json.loads(line.strip())
                    pattern_key = entry.get('pattern_key', 'unknown')
                    success = entry.get('success', False)
                    if success:
                        patterns[pattern_key] += 1
                except json.JSONDecodeError:
                    continue
                    
        return dict(patterns)
    
    def find_candidates(self, patterns: dict, threshold: int = 3) -> list:
        """找出达到阈值的技能候选"""
        candidates = []
        for pattern_key, count in patterns.items():
            if count >= threshold:
                candidates.append({
                    'pattern_key': pattern_key,
                    'count': count,
                    'status': 'candidate'
                })
        return candidates
    
    def generate_skill_proposal(self, pattern_key: str, count: int) -> str:
        """生成技能提案"""
        skill_name = pattern_key.replace('.', '-')
        timestamp = datetime.now().isoformat()
        
        return f"""---
name: {skill_name}
description: Auto-extracted skill from {count} successful executions
status: proposal
extracted_at: {timestamp}
---

# {skill_name.replace('-', ' ').title()}

## When to Use
(自动生成，需要人工补充)

## How to Use
(自动生成，需要人工补充)

## Extraction Source
- Pattern Key: {pattern_key}
- Success Count: {count}
- Source: .procedures/.execution-log.jsonl

## Status
- [ ] 人工审核
- [ ] 补充详细说明
- [ ] 测试验证
"""
    
    def update_patterns_file(self, candidates: list):
        """更新 PATTERNS.md"""
        # 读取现有内容
        existing = ""
        if self.patterns_file.exists():
            with open(self.patterns_file, 'r') as f:
                existing = f.read()
        
        # 添加新的候选
        new_entries = []
        for candidate in candidates:
            pattern_key = candidate['pattern_key']
            if f"[PAT-{pattern_key}]" not in existing:
                entry = f"""
## [PAT-{pattern_key.replace('.', '-')}] {pattern_key}

**Pattern-Key**: {pattern_key}
**Type**: best_practice
**First Seen**: {datetime.now().strftime('%Y-%m-%d')}
**Last Seen**: {datetime.now().strftime('%Y-%m-%d')}
**Recurrence Count**: {candidate['count']}
**Related Entries**: execution-log

### Pattern Description
检测到 {candidate['count']} 次成功的 {pattern_key} 操作

### Status
- [x] 候选 (recurrence >= 3, 可提取技能)
- [ ] 已提取 (已创建 skill)

---
"""
                new_entries.append(entry)
        
        if new_entries:
            # 追加到文件末尾
            with open(self.patterns_file, 'a') as f:
                f.write("\n".join(new_entries))
            print(f"📝 已记录 {len(new_entries)} 个新技能候选到 PATTERNS.md")
    
    def run(self, apply: bool = False):
        """运行技能提取器"""
        print("🦞 小爪技能提取器启动...")
        print(f"📂 工作目录: {self.workspace}")
        print()
        
        # 1. 扫描日志
        print("📊 扫描执行日志...")
        patterns = self.scan_logs()
        
        if not patterns:
            print("✅ 扫描完成，暂无可提取的模式")
            return
        
        print(f"   发现 {len(patterns)} 个操作模式:")
        for pk, count in sorted(patterns.items(), key=lambda x: -x[1]):
            print(f"   - {pk}: {count} 次")
        print()
        
        # 2. 找候选
        print("🔍 识别技能候选...")
        candidates = self.find_candidates(patterns)
        
        if not candidates:
            print("   暂无达到阈值的模式 (需要 ≥3 次)")
            return
        
        print(f"   发现 {len(candidates)} 个技能候选:")
        for c in candidates:
            print(f"   ⭐ {c['pattern_key']} ({c['count']} 次)")
        print()
        
        # 3. 更新模式文件
        self.update_patterns_file(candidates)
        
        # 4. 生成技能提案
        if apply:
            print("📝 生成技能提案...")
            for candidate in candidates:
                proposal = self.generate_skill_proposal(
                    candidate['pattern_key'],
                    candidate['count']
                )
                skill_name = candidate['pattern_key'].replace('.', '-')
                proposal_file = self.workspace / ".learnings" / f"SKILL-PROPOSAL-{skill_name}.md"
                
                with open(proposal_file, 'w') as f:
                    f.write(proposal)
                
                print(f"   ✅ 已生成: {proposal_file.name}")
            
            print()
            print("🎉 技能提取完成！请人工审核 .learnings/ 中的提案文件")
        else:
            print("💡 使用 --apply 参数来生成技能提案文件")

if __name__ == "__main__":
    import sys
    apply = "--apply" in sys.argv
    extractor = SkillExtractor()
    extractor.run(apply=apply)
