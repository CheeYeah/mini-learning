"""
macOS专用安装脚本 - 处理外部管理环境问题
"""
import subprocess
import sys
import os
from pathlib import Path

def print_header():
    """打印标题"""
    print("🍎 AI自动学习助手 - macOS专用安装脚本")
    print("=" * 50)
    print("解决 'externally-managed-environment' 问题")
    print()

def check_python_version():
    """检查Python版本"""
    version = sys.version_info
    print(f"当前Python版本: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ 需要Python 3.8或更高版本")
        return False
    
    print("✅ Python版本符合要求")
    return True

def create_virtual_environment():
    """创建虚拟环境"""
    venv_path = Path("venv")
    
    if venv_path.exists():
        print("✅ 虚拟环境已存在")
        return True
    
    print("🔄 创建虚拟环境...")
    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✅ 虚拟环境创建成功")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 虚拟环境创建失败: {e}")
        return False

def install_dependencies():
    """在虚拟环境中安装依赖"""
    venv_python = "./venv/bin/python"
    venv_pip = "./venv/bin/pip"
    
    print("🔄 升级pip...")
    try:
        subprocess.run([venv_pip, "install", "--upgrade", "pip"], check=True, capture_output=True)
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
    venv_python = "./venv/bin/python"
    
    print("🔄 安装Playwright浏览器...")
    try:
        subprocess.run([venv_python, "-m", "playwright", "install", "chromium"], check=True)
        print("✅ Playwright浏览器安装成功")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Playwright浏览器安装失败: {e}")
        print("可以稍后手动运行: ./venv/bin/python -m playwright install chromium")
        return False

def create_directories():
    """创建必要目录"""
    directories = ["logs", "data", "config"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
    print("✅ 必要目录创建完成")

def create_env_file():
    """创建环境配置文件"""
    if not Path(".env").exists() and Path(".env.example").exists():
        import shutil
        shutil.copy(".env.example", ".env")
        print("✅ 环境配置文件创建完成")

def test_installation():
    """测试安装"""
    venv_python = "./venv/bin/python"
    
    print("🔄 测试安装...")
    test_imports = [
        "customtkinter",
        "playwright", 
        "openai",
        "loguru",
        "pydantic"
    ]
    
    failed_imports = []
    for module in test_imports:
        try:
            result = subprocess.run([venv_python, "-c", f"import {module}"], 
                         check=True, capture_output=True, text=True)
            print(f"✅ {module}")
        except subprocess.CalledProcessError as e:
            print(f"❌ {module} - 错误: {e.stderr.strip()}")
            failed_imports.append(module)
    
    if failed_imports:
        print(f"\n⚠️ 以下模块导入失败: {', '.join(failed_imports)}")
        return False
    else:
        print("✅ 所有模块测试通过")
        return True

def main():
    """主安装流程"""
    print_header()
    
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
    
    # 安装Playwright
    install_playwright()
    
    # 创建目录和配置
    create_directories()
    create_env_file()
    
    # 测试安装
    if test_installation():
        print("\n🎉 安装完成！")
        print("\n📋 下一步操作:")
        print("1. 运行启动脚本: ./start.sh")
        print("2. 或者手动启动: ./venv/bin/python main.py")
        print("3. 在程序中配置AI模型")
        
        print(f"\n💡 虚拟环境位置: {Path('venv').absolute()}")
        print("如需手动激活: source venv/bin/activate")
    else:
        print("\n⚠️ 安装可能存在问题，请检查错误信息")
    
    input("\n按回车键退出...")

if __name__ == "__main__":
    main()