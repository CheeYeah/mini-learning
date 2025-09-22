"""
启动脚本 - 检查环境并启动程序（虚拟环境版本）
"""
import sys
import os
import subprocess
from pathlib import Path

def check_virtual_environment():
    """检查虚拟环境"""
    venv_path = Path("venv")
    if not venv_path.exists():
        print("❌ 虚拟环境不存在")
        print("请先运行安装脚本: python3 install.py")
        return False
    
    # 检查Python可执行文件
    if os.name == 'nt':  # Windows
        python_path = venv_path / "Scripts" / "python.exe"
    else:  # macOS/Linux
        python_path = venv_path / "bin" / "python"
    
    if not python_path.exists():
        print("❌ 虚拟环境Python不存在")
        print("请重新运行安装脚本: python3 install.py")
        return False
    
    print("✅ 虚拟环境检查通过")
    return str(python_path)

def check_dependencies(python_path):
    """检查关键依赖"""
    missing_deps = []
    
    deps_to_check = ["customtkinter", "playwright", "loguru", "openai"]
    
    for dep in deps_to_check:
        try:
            result = subprocess.run(
                [python_path, "-c", f"import {dep}"],
                capture_output=True,
                text=True
            )
            if result.returncode != 0:
                missing_deps.append(dep)
        except Exception:
            missing_deps.append(dep)
    
    if missing_deps:
        print("❌ 缺少以下依赖项:")
        for dep in missing_deps:
            print(f"  - {dep}")
        print("\n请重新运行安装脚本: python3 install.py")
        return False
    
    print("✅ 依赖检查通过")
    return True

def main():
    """主启动流程"""
    print("🚀 AI自动学习助手启动中...")
    
    # 检查虚拟环境
    python_path = check_virtual_environment()
    if not python_path:
        input("按回车键退出...")
        return
    
    # 检查依赖
    if not check_dependencies(python_path):
        input("按回车键退出...")
        return
    
    # 启动主程序
    try:
        print("✅ 环境检查完成，启动程序...")
        subprocess.run([python_path, "main.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ 程序启动失败: {e}")
        input("按回车键退出...")
    except KeyboardInterrupt:
        print("\n程序被用户中断")

if __name__ == "__main__":
    main()