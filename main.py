"""
AI自动学习助手 - 主程序入口
"""
import sys
import os
import asyncio
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# 导入日志配置
from src.utils.logger import setup_logger

# 导入主窗口
from src.gui.main_window import MainWindow

def check_dependencies():
    """检查依赖项"""
    missing_deps = []
    
    try:
        import customtkinter
    except ImportError:
        missing_deps.append("customtkinter")
    
    try:
        import playwright
    except ImportError:
        missing_deps.append("playwright")
    
    # browser-use已被Playwright替代，跳过检查
    # try:
    #     import browser_use
    # except ImportError:
    #     missing_deps.append("browser-use")
    
    try:
        import openai
    except ImportError:
        missing_deps.append("openai")
    
    if missing_deps:
        print("缺少以下依赖项:")
        for dep in missing_deps:
            print(f"  - {dep}")
        print("\n请运行以下命令安装依赖:")
        print("pip install -r requirements.txt")
        return False
    
    return True

def main():
    """主函数"""
    print("AI自动学习助手启动中...")
    
    # 检查依赖项
    if not check_dependencies():
        input("按回车键退出...")
        return
    
    try:
        # 初始化日志
        setup_logger()
        
        # 创建并运行主窗口
        app = MainWindow()
        app.run()
        
    except KeyboardInterrupt:
        print("\n程序被用户中断")
    except Exception as e:
        print(f"程序运行出错: {e}")
        import traceback
        traceback.print_exc()
        input("按回车键退出...")

if __name__ == "__main__":
    main()