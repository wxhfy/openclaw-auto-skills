# OpenClaw Auto-Generated Skills

> 🤖 由小爪自动进化系统生成的技能库

---

## 📖 简介

这是 OpenClaw 自动进化系统生成的技能库。这些技能通过分析操作模式自动提取，无需手动编写。

**核心特点：**
- ✅ 自动识别重复操作
- ✅ 自动提取最佳实践
- ✅ 自动封装为可复用技能
- ✅ 持续优化和进化

---

## 🎯 已生成的技能

### 1. File Create (`file-create/`)
- **功能**: 文件创建优化
- **触发次数**: 5 次
- **成功率**: 100%
- **生成时间**: 2026-06-01

### 2. File Read (`file-read/`)
- **功能**: 文件读取优化
- **触发次数**: 6 次
- **成功率**: 100%
- **生成时间**: 2026-04-27

### 3. Web Search (`web-search/`)
- **功能**: 网页搜索优化
- **触发次数**: 6 次
- **成功率**: 100%
- **生成时间**: 2026-04-27

---

## 🛠️ 使用方法

### 安装到 OpenClaw

```bash
# 克隆仓库
git clone https://github.com/yourusername/openclaw-auto-skills.git

# 复制技能到 OpenClaw 技能目录
cp -r skills/* ~/.openclaw/workspace/skills/

# 重启 OpenClaw 使技能生效
openclaw gateway restart
```

### 手动触发技能

技能会在相关操作时自动触发，也可以手动调用：

```bash
# 查看技能状态
openclaw skills list

# 测试技能
openclaw skills test file-create
```

---

## 📊 技能统计

| 技能名称 | 触发次数 | 成功率 | 生成时间 |
|----------|----------|--------|----------|
| file-create | 5 | 100% | 2026-06-01 |
| file-read | 6 | 100% | 2026-04-27 |
| web-search | 6 | 100% | 2026-04-27 |

**总计**: 3 个技能，17 次触发，100% 成功率

---

## 🔧 技术原理

### 自动进化流程

```
执行操作 → 记录日志 → 模式识别 → 技能提取 → 行为应用
    ↓           ↓           ↓           ↓           ↓
  (用户)     (自动)      (自动)      (自动)      (自动)
```

### 核心组件

1. **执行日志** (`.procedures/.execution-log.jsonl`)
   - 记录所有操作的详细信息
   - 包含操作类型、参数、结果、耗时

2. **模式识别** (`.procedures/intelligent_analyzer.py`)
   - 分析重复出现的操作模式
   - 识别成功操作的关键特征

3. **技能提取** (`.procedures/extract_skills.py`)
   - 将模式封装为可复用技能
   - 生成 SKILL.md 配置文件

4. **自动应用** (`.procedures/auto_evolution.py`)
   - 在相关操作时自动触发技能
   - 持续优化和进化

---

## 📈 进化历史

### 2026-06-01
- ✅ file-create 技能自动提取
- ✅ 操作日志累计 17 条

### 2026-04-27
- ✅ file-read 技能自动提取
- ✅ web-search 技能自动提取
- ✅ 自动进化系统 v2.0 上线

---

## 🔮 未来计划

- [ ] 支持更多操作类型的技能提取
- [ ] 技能效果的量化评估
- [ ] 跨会话的技能共享
- [ ] 技能组合和编排

---

## 📚 相关文档

- [OpenClaw 官方文档](https://docs.openclaw.ai)
- [自动进化系统设计](.procedures/AUTO_EVOLUTION.md)
- [程序性记忆系统](.procedures/PROCEDURES.md)

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建你的技能分支 (`git checkout -b feature/new-skill`)
3. 提交你的更改 (`git commit -m 'Add new skill'`)
4. 推送到分支 (`git push origin feature/new-skill`)
5. 创建 Pull Request

---

## 📄 许可证

MIT License

---

*由小爪自动进化系统生成 (๑•̀ㅂ•́)و✧*
