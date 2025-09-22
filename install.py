"""
安装脚本 - 自动安装依赖和配置环境（支持虚拟环境）
"""
import subprocess
import sys
import os
from pathlib import Path

def run_command(command, description, shell=True):
    """运行命令并显示进度"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=shell, check=True, capture_output=True, text=True)
        print(f"✅ {description}完成")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description}失败: {e}")
        if e.stderr:
            print(f"错误输出: {e.stderr}")
        return False

def check_python_version():
    """检查Python版本"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ 需要Python 3.8或更高版本")
        print(f"当前版本: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python版本检查通过: {version.major}.{version.minor}.{version.micro}")
    return True

def check_venv_exists():
    """检查虚拟环境是否存在"""
    venv_path = Path("venv")
    return venv_path.exists() and (venv_path / "bin" / "python").exists()

def create_virtual_environment():
    """创建虚拟环境"""
    if check_venv_exists():
        print("✅ 虚拟环境已存在")
        return True
    
    print("🔄 创建虚拟环境...")
    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✅ 虚拟环境创建完成")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 虚拟环境创建失败: {e}")
        return False

def get_venv_python():
    """获取虚拟环境中的Python路径"""
    if os.name == 'nt':  # Windows
        return str(Path("venv") / "Scripts" / "python.exe")
    else:  # macOS/Linux
        return str(Path("venv") / "bin" / "python")

def install_dependencies():
    """安装依赖到虚拟环境"""
    venv_python = get_venv_python()
    
    # 升级pip
    if not run_command(f'"{venv_python}" -m pip install --upgrade pip', "升级pip"):
        print("⚠️ pip升级失败，继续安装...")
    
    # 安装依赖
    if not run_command(f'"{venv_python}" -m pip install -r requirements.txt', "安装Python依赖"):
        print("❌ 依赖安装失败")
        return False
    
    return True

def install_playwright_browsers():
    """安装Playwright浏览器"""
    venv_python = get_venv_python()
    
    # 先检查playwright是否已安装
    try:
        subprocess.run([venv_python, "-c", "import playwright"], check=True, capture_output=True)
    except subprocess.CalledProcessError:
        print("❌ Playwright未正确安装")
        return False
    
    # 安装浏览器
    if not run_command(f'"{venv_python}" -m playwright install chromium', "安装Playwright浏览器"):
        print("❌ 浏览器安装失败")
        return False
    
    return True

def create_startup_scripts():
    """创建启动脚本"""
    venv_python = get_venv_python()
    
    # 更新Windows启动脚本
    windows_script = f'''@echo off
echo AI自动学习助手启动脚本 (Windows)
echo ================================

if not exist "venv" (
    echo 错误: 虚拟环境不存在，请先运行 python install.py
    pause
    exit /b 1
)

echo 启动AI自动学习助手...
"{venv_python}" main.py

pause'''
    
    with open("start.bat", "w", encoding="utf-8") as f:
        f.write(windows_script)
    
    # 更新macOS/Linux启动脚本
    unix_script = f'''#!/bin/bash

echo "AI自动学习助手启动脚本 (macOS/Linux)"
echo "================================"

if [ ! -d "venv" ]; then
    echo "错误: 虚拟环境不存在，请先运行 python3 install.py"
    exit 1
fi

echo "启动AI自动学习助手..."
"{venv_python}" main.py'''
    
    with open("start.sh", "w", encoding="utf-8") as f:
        f.write(unix_script)
    
    # 添加执行权限
    try:
        os.chmod("start.sh", 0o755)
    except:
        pass
    
    print("✅ 启动脚本更新完成")

def main():
    """主安装流程"""
    print("🚀 AI自动学习助手 - 安装程序（虚拟环境版本）")
    print("=" * 60)
    
    # 检查Python版本
    if not check_python_version():
        input("按回车键退出...")
        return
    
    # 创建虚拟环境
    if not create_virtual_environment():
        input("按回车键退出...")
        return
    
    # 安装依赖
    if not install_dependencies():
        input("按回车键退出...")
        return
    
    # 安装Playwright浏览器
    if not install_playwright_browsers():
        print("⚠️ 浏览器安装失败，可以稍后手动安装")
    
    # 创建必要的目录
    directories = ["logs", "data", "config"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
    print("✅ 创建必要目录完成")
    
    # 复制配置文件示例
    if not Path(".env").exists() and Path(".env.example").exists():
        import shutil
        shutil.copy(".env.example", ".env")
        print("✅ 创建配置文件 .env")
    
    # 更新启动脚本
    create_startup_scripts()
    
    print("\n🎉 安装完成！")
    print("\n📋 下一步操作:")
    print("1. 编辑 .env 文件，配置您的AI API密钥（可选）")
    print("2. 运行启动脚本:")
    print("   - Windows: 双击 start.bat")
    print("   - macOS/Linux: ./start.sh")
    print("3. 在程序中点击'AI配置'按钮完成AI模型配置")
    
    print(f"\n💡 虚拟环境已创建在: {Path('venv').absolute()}")
    print("如需手动激活虚拟环境:")
    if os.name == 'nt':
        print("   Windows: venv\\Scripts\\activate")
    else:
        print("   macOS/Linux: source venv/bin/activate")
    
    input("\n按回车键退出...")

if __name__ == "__main__":
    main()