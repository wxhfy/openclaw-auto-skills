#!/bin/bash
# OpenClaw Auto-Generated Skills 上传脚本

echo "=== OpenClaw Auto-Generated Skills 上传到 GitHub ==="

# 检查是否已经是 Git 仓库
if [ ! -d ".git" ]; then
    echo "❌ 还没有初始化 Git 仓库，请先运行 ./init-git.sh"
    exit 1
fi

# 检查是否有远程仓库
if ! git remote get-url origin &> /dev/null; then
    echo "⚠️ 还没有配置远程仓库"
    echo ""
    echo "请按以下步骤操作："
    echo "1. 在 GitHub 创建新仓库: openclaw-auto-skills"
    echo "2. 运行以下命令添加远程仓库："
    echo "   git remote add origin https://github.com/yourusername/openclaw-auto-skills.git"
    echo "3. 然后重新运行本脚本"
    exit 1
fi

# 推送代码
echo "1. 推送代码到 GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo "✅ 代码上传成功！"
    echo ""
    echo "仓库地址："
    git remote get-url origin
else
    echo "❌ 代码上传失败"
    echo "请检查："
    echo "1. GitHub 仓库是否已创建"
    echo "2. 远程仓库地址是否正确"
    echo "3. GitHub 认证是否配置"
    exit 1
fi
