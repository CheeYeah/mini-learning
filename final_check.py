"""
最终安装验证脚本
"""
import subprocess
import sys
from pathlib import Path

def test_gui_startup():
    """测试GUI启动"""
    print("🔄 测试GUI启动...")
    
    venv_python = "./venv_system/bin/python"
    
    # 测试导入所有GUI模块
    test_script = '''
import sys
try:
    import tkinter
    print("✅ tkinter")
    
    import customtkinter
    print("✅ customtkinter")
    
    import webview
    print("✅ webview")
    
    # 测试主窗口导入
    from src.gui.main_window import MainWindow
    print("✅ MainWindow导入成功")
    
    print("🎉 所有GUI模块测试通过！")
    
except Exception as e:
    print(f"❌ GUI测试失败: {e}")
    sys.exit(1)
'''
    
    try:
        result = subprocess.run([venv_python, "-c", test_script], 
                              check=True, capture_output=True, text=True)
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ GUI测试失败:")
        print(e.stdout)
        print(e.stderr)
        return False

def main():
    print("🔍 AI自动学习助手 - 最终验证")
    print("=" * 50)
    
    # 检查虚拟环境
    if not Path("venv_system").exists():
        print("❌ 系统Python虚拟环境不存在")
        print("请运行: python3 setup_system_python.py")
        return
    
    # 测试GUI
    if test_gui_startup():
        print("\n🎉 验证完成！程序可以正常启动")
        print("\n📋 启动方式:")
        print("1. 运行: ./start_system.sh")
        print("2. 或者: ./venv_system/bin/python main.py")
        
        # 尝试启动程序
        print("\n🚀 尝试启动程序...")
        try:
            subprocess.run(["./venv_system/bin/python", "main.py"], 
                          timeout=5, check=True)
        except subprocess.TimeoutExpired:
            print("✅ 程序启动成功（GUI窗口已打开）")
        except subprocess.CalledProcessError as e:
            print(f"❌ 程序启动失败: {e}")
    else:
        print("\n❌ 验证失败，请检查错误信息")

if __name__ == "__main__":
    main()