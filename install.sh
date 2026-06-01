#!/bin/bash
# OpenClaw Auto-Generated Skills 安装脚本

echo "=== OpenClaw Auto-Generated Skills 安装 ==="

# 检查 OpenClaw 是否安装
if ! command -v openclaw &> /dev/null; then
    echo "❌ OpenClaw 未安装，请先安装 OpenClaw"
    exit 1
fi

# 检查 OpenClaw 工作区目录
WORKSPACE_DIR="$HOME/.openclaw/workspace"
if [ ! -d "$WORKSPACE_DIR" ]; then
    echo "❌ OpenClaw 工作区目录不存在: $WORKSPACE_DIR"
    exit 1
fi

# 复制技能文件
echo "1. 复制技能文件..."
cp -r skills/* "$WORKSPACE_DIR/skills/"

# 检查是否成功
if [ $? -eq 0 ]; then
    echo "✅ 技能文件复制成功"
else
    echo "❌ 技能文件复制失败"
    exit 1
fi

# 复制进化系统脚本（可选）
read -p "是否安装自动进化系统脚本？(y/N): " install_scripts
if [[ "$install_scripts" =~ ^[Yy]$ ]]; then
    echo "2. 安装自动进化系统脚本..."
    mkdir -p "$WORKSPACE_DIR/.procedures"
    cp auto_evolution.py "$WORKSPACE_DIR/.procedures/"
    cp extract_skills.py "$WORKSPACE_DIR/.procedures/"
    cp intelligent_analyzer.py "$WORKSPACE_DIR/.procedures/"
    cp PROCEDURES.md "$WORKSPACE_DIR/.procedures/"
    cp AUTO_EVOLUTION.md "$WORKSPACE_DIR/.procedures/"
    echo "✅ 自动进化系统脚本安装成功"
fi

# 重启 OpenClaw
read -p "是否重启 OpenClaw 使技能生效？(y/N): " restart_openclaw
if [[ "$restart_openclaw" =~ ^[Yy]$ ]]; then
    echo "3. 重启 OpenClaw..."
    openclaw gateway restart
    if [ $? -eq 0 ]; then
        echo "✅ OpenClaw 重启成功"
    else
        echo "⚠️ OpenClaw 重启失败，请手动重启"
    fi
fi

echo ""
echo "=== 安装完成 ==="
echo ""
echo "已安装的技能："
echo "  - file-create: 文件创建优化"
echo "  - file-read: 文件读取优化"
echo "  - web-search: 网页搜索优化"
echo ""
echo "使用方法："
echo "  技能会在相关操作时自动触发"
echo "  查看技能状态: openclaw skills list"
