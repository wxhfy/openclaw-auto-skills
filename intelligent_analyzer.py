#!/usr/bin/env python3
"""
Intelligent Pattern Analyzer
智能模式分析器 - AI驱动的模式识别和技能评估

功能:
- 分析操作序列，识别复杂模式
- 评估技能的实际价值
- 生成优化建议
"""

import json
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
import re

class IntelligentPatternAnalyzer:
    def __init__(self, workspace_path: str = None):
        self.workspace = Path(workspace_path or Path.home() / ".openclaw/workspace")
        self.log_file = self.workspace / ".procedures" / ".execution-log.jsonl"
        
    def analyze_patterns(self):
        """分析操作模式，识别复杂模式"""
        print("🧠 智能模式分析器启动...")
        print()
        
        # 读取执行日志
        entries = self._load_entries()
        if not entries:
            print("📭 暂无数据")
            return
        
        # 分析 1: 单操作频率
        single_patterns = self._analyze_single_patterns(entries)
        
        # 分析 2: 操作序列
        sequence_patterns = self._analyze_sequences(entries)
        
        # 分析 3: 操作上下文
        context_patterns = self._analyze_contexts(entries)
        
        # 分析 4: 技能价值评估
        skill_values = self._evaluate_skill_values(single_patterns, entries)
        
        # 输出报告
        self._print_report(single_patterns, sequence_patterns, context_patterns, skill_values)
    
    def _load_entries(self):
        """加载执行日志"""
        entries = []
        if not self.log_file.exists():
            return entries
        
        with open(self.log_file, 'r') as f:
            for line in f:
                try:
                    entry = json.loads(line.strip())
                    entries.append(entry)
                except:
                    continue
        return entries
    
    def _analyze_single_patterns(self, entries):
        """分析单个操作模式"""
        patterns = defaultdict(lambda: {'count': 0, 'success': 0, 'contexts': []})
        
        for entry in entries:
            pk = entry.get('pattern_key', 'unknown')
            patterns[pk]['count'] += 1
            if entry.get('success'):
                patterns[pk]['success'] += 1
            if entry.get('context'):
                patterns[pk]['contexts'].append(entry['context'])
        
        # 计算统计信息
        result = []
        for pk, data in patterns.items():
            success_rate = data['success'] / data['count'] if data['count'] > 0 else 0
            result.append({
                'pattern': pk,
                'count': data['count'],
                'success_rate': success_rate,
                'value': self._calculate_pattern_value(pk, data['count'], success_rate)
            })
        
        return sorted(result, key=lambda x: x['value'], reverse=True)
    
    def _analyze_sequences(self, entries):
        """分析操作序列模式"""
        # 按时间排序
        sorted_entries = sorted(entries, key=lambda x: x.get('timestamp', ''))
        
        # 检测连续操作序列
        sequences = defaultdict(int)
        window_size = 3  # 检测连续3个操作的序列
        
        for i in range(len(sorted_entries) - window_size + 1):
            seq = tuple(e.get('pattern_key', 'unknown') for e in sorted_entries[i:i+window_size])
            # 只记录成功的序列
            if all(e.get('success') for e in sorted_entries[i:i+window_size]):
                sequences[seq] += 1
        
        # 过滤掉只出现1次的序列
        return [(seq, count) for seq, count in sequences.items() if count >= 2]
    
    def _analyze_contexts(self, entries):
        """分析操作上下文"""
        context_keywords = defaultdict(lambda: defaultdict(int))
        
        for entry in entries:
            if not entry.get('success'):
                continue
            
            pk = entry.get('pattern_key', 'unknown')
            context = entry.get('context', {})
            user_request = context.get('user_request', '')
            
            # 提取关键词
            keywords = self._extract_keywords(user_request)
            for kw in keywords:
                context_keywords[pk][kw] += 1
        
        return context_keywords
    
    def _evaluate_skill_values(self, patterns, entries):
        """评估技能的实际价值"""
        values = []
        
        for p in patterns:
            pk = p['pattern']
            count = p['count']
            success_rate = p['success_rate']
            
            # 计算价值分数
            # 考虑因素：频率、成功率、可复用性、复杂度
            
            # 频率分数 (0-30)
            freq_score = min(count * 3, 30)
            
            # 成功率分数 (0-35)
            success_score = success_rate * 35
            
            # 可复用性分数 (0-20)
            reusability = self._estimate_reusability(pk)
            
            # 复杂度分数 (0-15)
            complexity = self._estimate_complexity(pk)
            
            total_score = freq_score + success_score + reusability + complexity
            
            values.append({
                'pattern': pk,
                'score': total_score,
                'breakdown': {
                    'frequency': freq_score,
                    'success_rate': success_score,
                    'reusability': reusability,
                    'complexity': complexity
                },
                'recommendation': self._get_recommendation(total_score, count, success_rate)
            })
        
        return sorted(values, key=lambda x: x['score'], reverse=True)
    
    def _calculate_pattern_value(self, pattern, count, success_rate):
        """计算模式价值"""
        return count * success_rate * 10
    
    def _extract_keywords(self, text):
        """提取关键词"""
        if not text:
            return []
        # 简单的关键词提取
        words = re.findall(r'[\w\u4e00-\u9fff]+', text.lower())
        return [w for w in words if len(w) > 1][:5]
    
    def _estimate_reusability(self, pattern):
        """估计可复用性分数"""
        # 通用操作可复用性高
        generic_patterns = ['web.search', 'file.read', 'file.write', 'exec.run']
        if pattern in generic_patterns:
            return 20
        elif '.' in pattern:
            return 15
        else:
            return 10
    
    def _estimate_complexity(self, pattern):
        """估计复杂度分数"""
        # 复杂操作价值更高
        complex_patterns = ['deploy', 'build', 'analyze', 'optimize']
        for cp in complex_patterns:
            if cp in pattern:
                return 15
        return 8
    
    def _get_recommendation(self, score, count, success_rate):
        """获取建议"""
        if score >= 70:
            return "⭐ 强烈推荐提取为技能"
        elif score >= 50:
            return "🔍 值得考虑提取"
        elif count >= 3 and success_rate >= 0.8:
            return "📝 观察中，继续积累数据"
        else:
            return "⚠️ 暂不建议提取"
    
    def _print_report(self, single_patterns, sequence_patterns, context_patterns, skill_values):
        """输出分析报告"""
        print("=" * 60)
        print("📊 模式分析报告")
        print("=" * 60)
        
        print("\n### 单操作模式 (按价值排序)")
        print("-" * 60)
        for i, p in enumerate(single_patterns[:10], 1):
            status = "⭐" if p['value'] >= 50 else "📝"
            print(f"{i}. {status} {p['pattern']}")
            print(f"   次数: {p['count']} | 成功率: {p['success_rate']:.0%} | 价值: {p['value']:.1f}")
        
        if sequence_patterns:
            print("\n### 操作序列模式")
            print("-" * 60)
            for seq, count in sequence_patterns[:5]:
                print(f"• {' → '.join(seq)} ({count}次)")
        
        print("\n### 技能价值评估")
        print("-" * 60)
        for v in skill_values[:10]:
            print(f"• {v['pattern']}: {v['score']:.1f}分")
            print(f"  {v['recommendation']}")
        
        print("\n" + "=" * 60)


if __name__ == "__main__":
    analyzer = IntelligentPatternAnalyzer()
    analyzer.analyze_patterns()
