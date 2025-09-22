@echo off
echo AI自动学习助手启动脚本 (Windows)
echo ================================

REM 检查虚拟环境是否存在
if not exist "venv" (
    echo 错误: 虚拟环境不存在，请先运行安装脚本
    echo 运行: python install.py
    pause
    exit /b 1
)

REM 检查虚拟环境中的Python
if not exist "venv\Scripts\python.exe" (
    echo 错误: 虚拟环境Python不存在，请重新安装
    echo 运行: python install.py
    pause
    exit /b 1
)

echo 启动AI自动学习助手...
"venv\Scripts\python.exe" main.py

pause