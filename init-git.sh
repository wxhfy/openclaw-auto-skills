#!/bin/bash
# OpenClaw Auto-Generated Skills 初始化脚本

echo "=== OpenClaw Auto-Generated Skills 初始化 ==="

# 检查是否已经是 Git 仓库
if [ -d ".git" ]; then
    echo "⚠️ 已经是 Git 仓库"
    exit 1
fi

# 初始化 Git 仓库
echo "1. 初始化 Git 仓库..."
git init

# 添加文件
echo "2. 添加文件..."
git add .

# 创建初始提交
echo "3. 创建初始提交..."
git commit -m "Initial commit: OpenClaw auto-generated skills

- file-create: 文件创建优化 (5次触发, 100%成功率)
- file-read: 文件读取优化 (6次触发, 100%成功率)
- web-search: 网页搜索优化 (6次触发, 100%成功率)
- 自动进化系统核心脚本
- 程序性记忆文档

由小爪自动进化系统生成"

echo "=== 初始化完成 ==="
echo ""
echo "下一步："
echo "1. 在 GitHub 创建新仓库: openclaw-auto-skills"
echo "2. 添加远程仓库: git remote add origin https://github.com/yourusername/openclaw-auto-skills.git"
echo "3. 推送代码: git push -u origin main"
