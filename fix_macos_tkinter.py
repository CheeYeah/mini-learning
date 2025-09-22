"""
macOS Tkinter修复脚本
"""
import subprocess
import sys
import os

def print_header():
    print("🔧 macOS Tkinter修复脚本")
    print("=" * 40)

def check_tkinter():
    """检查Tkinter是否可用"""
    try:
        import tkinter
        print("✅ Tkinter 已可用")
        return True
    except ImportError as e:
        print(f"❌ Tkinter 不可用: {e}")
        return False

def check_homebrew():
    """检查Homebrew是否安装"""
    try:
        subprocess.run(["brew", "--version"], check=True, capture_output=True)
        print("✅ Homebrew 已安装")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Homebrew 未安装")
        return False

def install_python_tk():
    """安装支持Tkinter的Python"""
    print("🔄 安装支持Tkinter的Python...")
    
    try:
        # 安装python-tk
        subprocess.run(["brew", "install", "python-tk"], check=True)
        print("✅ python-tk 安装成功")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ python-tk 安装失败: {e}")
        return False

def suggest_solutions():
    """建议解决方案"""
    print("\n💡 解决方案建议:")
    print("1. 安装支持Tkinter的Python:")
    print("   brew install python-tk")
    print("   brew install tcl-tk")
    
    print("\n2. 或者使用系统Python:")
    print("   /usr/bin/python3 -m venv venv_system")
    print("   source venv_system/bin/activate")
    
    print("\n3. 或者安装pyenv并使用完整的Python:")
    print("   brew install pyenv")
    print("   pyenv install 3.11.9")
    print("   pyenv local 3.11.9")
    
    print("\n4. 检查当前Python是否支持Tkinter:")
    print("   python3 -c 'import tkinter; print(\"Tkinter可用\")'")

def main():
    print_header()
    
    # 检查Tkinter
    if check_tkinter():
        print("✅ 系统已支持Tkinter，无需修复")
        return
    
    # 检查Homebrew
    if not check_homebrew():
        print("❌ 需要先安装Homebrew: https://brew.sh/")
        suggest_solutions()
        return
    
    # 尝试安装python-tk
    print("🔄 尝试修复Tkinter问题...")
    
    if install_python_tk():
        print("✅ 修复完成，请重新运行程序")
    else:
        print("❌ 自动修复失败")
        suggest_solutions()
    
    input("\n按回车键退出...")

if __name__ == "__main__":
    main()