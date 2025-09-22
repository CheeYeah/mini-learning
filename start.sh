#!/bin/bash

echo "AI自动学习助手启动脚本 (macOS/Linux)"
echo "================================"

# 检查虚拟环境是否存在
if [ ! -d "venv" ]; then
    echo "错误: 虚拟环境不存在，请先运行安装脚本"
    echo "运行: python3 install.py"
    exit 1
fi

# 检查虚拟环境中的Python
if [ ! -f "venv/bin/python" ]; then
    echo "错误: 虚拟环境Python不存在，请重新安装"
    echo "运行: python3 install.py"
    exit 1
fi

echo "启动AI自动学习助手..."
./venv/bin/python main.py