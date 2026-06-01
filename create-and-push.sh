#!/bin/bash
# 创建 GitHub 仓库并推送

echo "=== 创建 GitHub 仓库并推送 ==="

# 仓库信息
REPO_NAME="openclaw-auto-skills"
REPO_DESC="🤖 OpenClaw auto-generated skills with AI review optimization"
REPO_VISIBILITY="public"

echo "仓库名称: $REPO_NAME"
echo "仓库描述: $REPO_DESC"
echo "仓库可见性: $REPO_VISIBILITY"
echo ""

# 检查 SSH 认证
echo "=== 检查 SSH 认证 ==="
ssh -T git@github.com 2>&1 | head -5
echo ""

# 创建仓库
echo "=== 创建仓库 ==="
echo "请在 GitHub 上创建仓库:"
echo "1. 访问: https://github.com/new"
echo "2. 仓库名称: $REPO_NAME"
echo "3. 描述: $REPO_DESC"
echo "4. 可见性: $REPO_VISIBILITY"
echo "5. 不要初始化 README, .gitignore, LICENSE"
echo "6. 点击 'Create repository'"
echo ""

read -p "创建完成后按 Enter 继续..."

# 推送代码
echo "=== 推送代码 ==="
git push -u origin master

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ 推送成功！"
    echo ""
    echo "仓库地址: https://github.com/wxhfy/$REPO_NAME"
    echo ""
    echo "📊 仓库统计:"
    echo "  - 文件数量: $(find . -type f -not -path './.git/*' | wc -l)"
    echo "  - 仓库大小: $(du -sh . | cut -f1)"
    echo "  - 提交数量: $(git log --oneline | wc -l)"
    echo ""
    echo "🎯 包含内容:"
    echo "  - 3 个自动生成的技能"
    echo "  - 1 个技能提取器"
    echo "  - 完整的自动进化系统"
    echo "  - AI 审查优化文件"
else
    echo ""
    echo "❌ 推送失败"
    echo "请检查:"
    echo "1. GitHub 仓库是否已创建"
    echo "2. SSH 认证是否配置"
    echo "3. 网络连接是否正常"
fi
