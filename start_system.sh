#!/bin/bash

echo "AI自动学习助手启动脚本 (系统Python版本)"
echo "================================"

if [ ! -d "venv_system" ]; then
    echo "错误: 系统Python虚拟环境不存在"
    echo "请运行: python3 setup_system_python.py"
    exit 1
fi

if [ ! -f "venv_system/bin/python" ]; then
    echo "错误: 虚拟环境Python不存在"
    echo "请重新运行: python3 setup_system_python.py"
    exit 1
fi

echo "启动AI自动学习助手..."
./venv_system/bin/python main.py