"""
使用系统Python的安装脚本（解决Tkinter问题）
"""
import subprocess
import sys
import os
from pathlib import Path

def print_header():
    print("🐍 AI自动学习助手 - 系统Python安装脚本")
    print("=" * 50)
    print("使用系统Python解决Tkinter问题")
    print()

def check_system_python():
    """检查系统Python"""
    system_python = "/usr/bin/python3"
    
    if not Path(system_python).exists():
        print("❌ 系统Python不存在")
        return False
    
    try:
        # 检查版本
        result = subprocess.run([system_python, "--version"], 
                              capture_output=True, text=True)
        print(f"✅ 系统Python: {result.stdout.strip()}")
        
        # 检查Tkinter
        subprocess.run([system_python, "-c", "import tkinter"], 
                      check=True, capture_output=True)
        print("✅ 系统Python支持Tkinter")
        return True
        
    except subprocess.CalledProcessError:
        print("❌ 系统Python不支持Tkinter")
        return False

def create_system_venv():
    """使用系统Python创建虚拟环境"""
    venv_path = Path("venv_system")
    
    if venv_path.exists():
        print("✅ 系统Python虚拟环境已存在")
        return True
    
    print("🔄 使用系统Python创建虚拟环境...")
    try:
        subprocess.run(["/usr/bin/python3", "-m", "venv", "venv_system"], check=True)
        print("✅ 系统Python虚拟环境创建成功")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 虚拟环境创建失败: {e}")
        return False

def install_dependencies():
    """安装依赖"""
    venv_python = "./venv_system/bin/python"
    venv_pip = "./venv_system/bin/pip"
    
    print("🔄 升级pip...")
    try:
        subprocess.run([venv_pip, "install", "--upgrade", "pip"], 
                      check=True, capture_output=True)
        print("✅ pip升级成功")
    except subprocess.CalledProcessError:
        print("⚠️ pip升级失败，继续安装...")
    
    print("🔄 安装Python依赖...")
    try:
        subprocess.run([venv_pip, "install", "-r", "requirements.txt"], check=True)
        print("✅ 依赖安装成功")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 依赖安装失败: {e}")
        return False

def install_playwright():
    """安装Playwright浏览器"""
    venv_python = "./venv_system/bin/python"
    
    print("🔄 安装Playwright浏览器...")
    try:
        subprocess.run([venv_python, "-m", "playwright", "install", "chromium"], 
                      check=True)
        print("✅ Playwright浏览器安装成功")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Playwright浏览器安装失败: {e}")
        return False

def test_installation():
    """测试安装"""
    venv_python = "./venv_system/bin/python"
    
    print("🔄 测试安装...")
    
    # 测试Tkinter
    try:
        subprocess.run([venv_python, "-c", "import tkinter; print('Tkinter OK')"], 
                      check=True, capture_output=True)
        print("✅ Tkinter")
    except subprocess.CalledProcessError:
        print("❌ Tkinter")
        return False
    
    # 测试其他模块
    test_modules = ["customtkinter", "playwright", "openai", "loguru"]
    failed_modules = []
    
    for module in test_modules:
        try:
            subprocess.run([venv_python, "-c", f"import {module}"], 
                          check=True, capture_output=True)
            print(f"✅ {module}")
        except subprocess.CalledProcessError:
            print(f"❌ {module}")
            failed_modules.append(module)
    
    if failed_modules:
        print(f"\n⚠️ 以下模块测试失败: {', '.join(failed_modules)}")
        return False
    else:
        print("✅ 所有模块测试通过")
        return True

def create_startup_scripts():
    """创建启动脚本"""
    # 更新启动脚本使用系统Python虚拟环境
    
    # macOS/Linux启动脚本
    unix_script = '''#!/bin/bash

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
./venv_system/bin/python main.py'''
    
    with open("start_system.sh", "w") as f:
        f.write(unix_script)
    
    # 添加执行权限
    try:
        os.chmod("start_system.sh", 0o755)
        print("✅ 启动脚本创建完成: start_system.sh")
    except:
        print("⚠️ 无法设置执行权限")

def main():
    print_header()
    
    # 检查系统Python
    if not check_system_python():
        print("❌ 系统Python不可用，请尝试其他解决方案")
        input("按回车键退出...")
        return
    
    # 创建虚拟环境
    if not create_system_venv():
        input("按回车键退出...")
        return
    
    # 安装依赖
    if not install_dependencies():
        input("按回车键退出...")
        return
    
    # 安装Playwright
    install_playwright()
    
    # 创建目录
    for directory in ["logs", "data", "config"]:
        Path(directory).mkdir(exist_ok=True)
    print("✅ 必要目录创建完成")
    
    # 创建配置文件
    if not Path(".env").exists() and Path(".env.example").exists():
        import shutil
        shutil.copy(".env.example", ".env")
        print("✅ 环境配置文件创建完成")
    
    # 创建启动脚本
    create_startup_scripts()
    
    # 测试安装
    if test_installation():
        print("\n🎉 安装完成！")
        print("\n📋 下一步操作:")
        print("1. 运行启动脚本: ./start_system.sh")
        print("2. 或者手动启动: ./venv_system/bin/python main.py")
        print("3. 在程序中配置AI模型")
        
        print(f"\n💡 系统Python虚拟环境位置: {Path('venv_system').absolute()}")
        print("如需手动激活: source venv_system/bin/activate")
    else:
        print("\n⚠️ 安装可能存在问题，请检查错误信息")
    
    input("\n按回车键退出...")

if __name__ == "__main__":
    main()