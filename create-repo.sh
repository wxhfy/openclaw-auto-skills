#!/bin/bash
# 使用 GitHub API 创建仓库

echo "=== 使用 GitHub API 创建仓库 ==="

# 仓库信息
REPO_NAME="openclaw-auto-skills"
REPO_DESC="🤖 OpenClaw auto-generated skills with AI review optimization"
REPO_VISIBILITY="public"

echo "仓库名称: $REPO_NAME"
echo "仓库描述: $REPO_DESC"
echo "仓库可见性: $REPO_VISIBILITY"
echo ""

# 检查是否有 GitHub token
if [ -z "$GITHUB_TOKEN" ]; then
    echo "❌ 未找到 GITHUB_TOKEN 环境变量"
    echo ""
    echo "请按以下步骤操作："
    echo "1. 访问: https://github.com/settings/tokens"
    echo "2. 创建 Personal Access Token"
    echo "3. 权限: repo (完整访问)"
    echo "4. 设置环境变量: export GITHUB_TOKEN=your_token"
    echo "5. 重新运行本脚本"
    exit 1
fi

echo "✅ 找到 GITHUB_TOKEN"
echo ""

# 创建仓库
echo "=== 创建仓库 ==="
response=$(curl -s -w "\n%{http_code}" \
    -X POST \
    -H "Authorization: token $GITHUB_TOKEN" \
    -H "Accept: application/vnd.github.v3+json" \
    https://api.github.com/user/repos \
    -d "{
        \"name\": \"$REPO_NAME\",
        \"description\": \"$REPO_DESC\",
        \"private\": false,
        \"auto_init\": false,
        \"gitignore_template\": \"\",
        \"license_template\": \"\"
    }")

# 解析响应
http_code=$(echo "$response" | tail -n1)
body=$(echo "$response" | sed '$d')

if [ "$http_code" = "201" ]; then
    echo "✅ 仓库创建成功！"
    echo ""
    echo "仓库地址: https://github.com/wxhfy/$REPO_NAME"
    echo ""
    
    # 推送代码
    echo "=== 推送代码 ==="
    git push -u origin master
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "✅ 推送成功！"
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
        echo "请检查 SSH 认证配置"
    fi
else
    echo "❌ 仓库创建失败"
    echo "HTTP 状态码: $http_code"
    echo "响应: $body"
fi
