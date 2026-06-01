# OpenClaw Auto-Generated Skills 使用指南

> 🤖 由小爪自动进化系统生成的技能库

---

## 🚀 快速开始

### 1. 克隆仓库

```bash
git clone https://github.com/yourusername/openclaw-auto-skills.git
cd openclaw-auto-skills
```

### 2. 安装技能

```bash
# 运行安装脚本
./install.sh
```

安装脚本会：
- 复制技能文件到 OpenClaw 工作区
- 可选安装自动进化系统脚本
- 可选重启 OpenClaw 使技能生效

### 3. 验证安装

```bash
# 查看技能状态
openclaw skills list

# 测试技能
openclaw skills test file-create
```

---

## 📦 包含的技能

### 1. File Create (`file-create/`)
- **功能**: 文件创建优化
- **触发条件**: 执行 `file.create` 操作时
- **优化效果**: 自动应用最佳实践

### 2. File Read (`file-read/`)
- **功能**: 文件读取优化
- **触发条件**: 执行 `file.read` 操作时
- **优化效果**: 自动应用最佳实践

### 3. Web Search (`web-search/`)
- **功能**: 网页搜索优化
- **触发条件**: 执行 `web.search` 操作时
- **优化效果**: 自动应用最佳实践

---

## 🔧 手动安装

如果不想使用安装脚本，可以手动安装：

```bash
# 复制技能文件
cp -r skills/* ~/.openclaw/workspace/skills/

# 复制进化系统脚本（可选）
mkdir -p ~/.openclaw/workspace/.procedures
cp auto_evolution.py ~/.openclaw/workspace/.procedures/
cp extract_skills.py ~/.openclaw/workspace/.procedures/
cp intelligent_analyzer.py ~/.openclaw/workspace/.procedures/
cp PROCEDURES.md ~/.openclaw/workspace/.procedures/
cp AUTO_EVOLUTION.md ~/.openclaw/workspace/.procedures/

# 重启 OpenClaw
openclaw gateway restart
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

## 🛠️ 自动进化系统

### 核心脚本

- `auto_evolution.py` - 自动进化主脚本
- `extract_skills.py` - 技能提取脚本
- `intelligent_analyzer.py` - 智能分析器

### 使用方法

```bash
# 查看进化状态
python3 ~/.openclaw/workspace/.procedures/auto_evolution.py status

# 手动触发进化
python3 ~/.openclaw/workspace/.procedures/auto_evolution.py evolve

# 查看执行日志
cat ~/.openclaw/workspace/.procedures/.execution-log.jsonl
```

### 自动触发

自动进化系统会在以下情况自动运行：
- 每次 heartbeat 时
- 有新的操作记录时
- 距离上次进化 > 1 小时时

---

## 🔍 技能工作原理

### 自动进化流程

```
执行操作 → 记录日志 → 模式识别 → 技能提取 → 行为应用
    ↓           ↓           ↓           ↓           ↓
  (用户)     (自动)      (自动)      (自动)      (自动)
```

### 模式识别

系统会分析：
1. **操作类型**: file.create, file.read, web.search 等
2. **成功模式**: 哪些操作总是成功
3. **失败模式**: 哪些操作容易失败
4. **优化空间**: 哪些操作可以优化

### 技能提取

当某个操作：
- 成功次数 ≥ 3 次
- 成功率 ≥ 70%

系统会自动：
1. 提取操作的最佳实践
2. 生成 SKILL.md 配置文件
3. 添加到技能目录
4. 在相关操作时自动触发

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
- [ ] 技能版本管理

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

### 添加新技能

1. Fork 本仓库
2. 创建你的技能分支 (`git checkout -b feature/new-skill`)
3. 在 `skills/` 目录下创建新技能目录
4. 添加 `SKILL.md` 配置文件
5. 提交你的更改 (`git commit -m 'Add new skill'`)
6. 推送到分支 (`git push origin feature/new-skill`)
7. 创建 Pull Request

### 报告问题

如果遇到问题，请在 GitHub 上创建 Issue，并包含：
- 问题描述
- 复现步骤
- 错误日志
- 环境信息

---

## 📚 相关文档

- [OpenClaw 官方文档](https://docs.openclaw.ai)
- [自动进化系统设计](AUTO_EVOLUTION.md)
- [程序性记忆系统](PROCEDURES.md)

---

## 📄 许可证

MIT License

---

*由小爪自动进化系统生成 (๑•̀ㅂ•́)و✧*
