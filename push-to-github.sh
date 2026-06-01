#!/bin/bash
# OpenClaw Auto-Generated Skills 推送到 GitHub 脚本

echo "=== OpenClaw Auto-Generated Skills 推送到 GitHub ==="

# 检查是否已经是 Git 仓库
if [ ! -d ".git" ]; then
    echo "❌ 还没有初始化 Git 仓库，请先运行 ./init-git.sh"
    exit 1
fi

# 检查是否有远程仓库
if git remote get-url origin &> /dev/null; then
    echo "✅ 已配置远程仓库"
    git remote -v
else
    echo "⚠️ 还没有配置远程仓库"
    echo ""
    echo "请按以下步骤操作："
    echo "1. 在 GitHub 创建新仓库: openclaw-auto-skills"
    echo "2. 运行以下命令添加远程仓库："
    echo "   git remote add origin https://github.com/wxhfy/openclaw-auto-skills.git"
    echo "3. 然后重新运行本脚本"
    echo ""
    echo "或者，如果你想使用其他仓库地址，请输入："
    read -p "GitHub 仓库地址: " repo_url
    if [ -n "$repo_url" ]; then
        git remote add origin "$repo_url"
        echo "✅ 远程仓库已添加"
    else
        echo "❌ 未提供仓库地址，退出"
        exit 1
    fi
fi

# 推送代码
echo ""
echo "=== 推送代码到 GitHub ==="
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ 代码上传成功！"
    echo ""
    echo "仓库地址："
    git remote get-url origin
    echo ""
    echo "📊 仓库统计："
    echo "  - 文件数量: $(find . -type f -not -path './.git/*' | wc -l)"
    echo "  - 仓库大小: $(du -sh . | cut -f1)"
    echo "  - 提交数量: $(git log --oneline | wc -l)"
    echo ""
    echo "🎯 包含内容："
    echo "  - 3 个自动生成的技能"
    echo "  - 自动进化系统核心脚本"
    echo "  - AI 审查优化文件"
    echo "  - 完整的文档和安装脚本"
else
    echo ""
    echo "❌ 代码上传失败"
    echo "请检查："
    echo "1. GitHub 仓库是否已创建"
    echo "2. 远程仓库地址是否正确"
    echo "3. GitHub 认证是否配置"
    echo "4. 网络连接是否正常"
    exit 1
fi
