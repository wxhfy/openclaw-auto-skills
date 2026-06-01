#!/bin/bash
# OpenClaw Auto-Generated Skills 安装脚本

echo "=== OpenClaw Auto-Generated Skills 安装 ==="

# 检查 OpenClaw 工作区目录
WORKSPACE_DIR="$HOME/.openclaw/workspace"
if [ ! -d "$WORKSPACE_DIR" ]; then
    echo "❌ OpenClaw 工作区目录不存在: $WORKSPACE_DIR"
    exit 1
fi

# 复制技能文件
echo "1. 复制技能文件..."
cp -r skills/* "$WORKSPACE_DIR/skills/"

if [ $? -eq 0 ]; then
    echo "✅ 技能文件复制成功"
else
    echo "❌ 技能文件复制失败"
    exit 1
fi

echo ""
echo "=== 安装完成 ==="
echo ""
echo "已安装的技能："
echo "  - file-create: 文件创建优化"
echo "  - file-read: 文件读取优化"
echo "  - web-search: 网页搜索优化"
