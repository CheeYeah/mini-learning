"""
系统检查脚本 - 验证项目完整性和环境配置
"""
import sys
import os
from pathlib import Path
import importlib.util

def check_file_structure():
    """检查文件结构"""
    print("📁 检查项目文件结构...")
    
    required_files = [
        "main.py",
        "requirements.txt",
        "config/settings.py",
        "src/ai/client.py",
        "src/core/browser_controller.py",
        "src/gui/main_window.py",
        "src/gui/ai_config_window.py",
        "src/gui/batch_learning_window.py",
        "src/gui/log_viewer_window.py",
        "src/utils/logger.py",
        "src/utils/config_validator.py"
    ]
    
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)
    
    if missing_files:
        print("❌ 缺少以下文件:")
        for file in missing_files:
            print(f"  - {file}")
        return False
    else:
        print("✅ 文件结构检查通过")
        return True

def check_python_imports():
    """检查Python模块导入"""
    print("\n🐍 检查Python模块导入...")
    
    modules_to_check = [
        ("config.settings", "配置模块"),
        ("src.ai.client", "AI客户端模块"),
        ("src.core.browser_controller", "浏览器控制模块"),
        ("src.gui.main_window", "主窗口模块"),
        ("src.utils.logger", "日志模块")
    ]
    
    failed_imports = []
    for module_name, description in modules_to_check:
        try:
            spec = importlib.util.find_spec(module_name)
            if spec is None:
                failed_imports.append(f"{description} ({module_name})")
            else:
                print(f"✅ {description}")
        except Exception as e:
            failed_imports.append(f"{description} ({module_name}): {e}")
    
    if failed_imports:
        print("❌ 以下模块导入失败:")
        for failed in failed_imports:
            print(f"  - {failed}")
        return False
    else:
        print("✅ 模块导入检查通过")
        return True

def check_dependencies():
    """检查外部依赖"""
    print("\n📦 检查外部依赖...")
    
    dependencies = [
        ("customtkinter", "CustomTkinter GUI框架"),
        ("playwright", "Playwright浏览器自动化"),
        ("openai", "OpenAI客户端"),
        ("loguru", "Loguru日志系统"),
        ("pydantic", "Pydantic数据验证")
    ]
    
    missing_deps = []
    for dep_name, description in dependencies:
        try:
            __import__(dep_name)
            print(f"✅ {description}")
        except ImportError:
            missing_deps.append(f"{description} ({dep_name})")
    
    if missing_deps:
        print("❌ 缺少以下依赖:")
        for dep in missing_deps:
            print(f"  - {dep}")
        print("\n请运行: pip install -r requirements.txt")
        return False
    else:
        print("✅ 依赖检查通过")
        return True

def check_directories():
    """检查必要目录"""
    print("\n📂 检查必要目录...")
    
    required_dirs = ["config", "logs", "data", "src", "src/ai", "src/core", "src/gui", "src/utils"]
    
    for dir_path in required_dirs:
        path = Path(dir_path)
        if not path.exists():
            try:
                path.mkdir(parents=True, exist_ok=True)
                print(f"✅ 创建目录: {dir_path}")
            except Exception as e:
                print(f"❌ 无法创建目录 {dir_path}: {e}")
                return False
        else:
            print(f"✅ 目录存在: {dir_path}")
    
    return True

def main():
    """主检查流程"""
    print("🔍 AI自动学习助手 - 系统检查")
    print("=" * 50)
    
    checks = [
        ("文件结构", check_file_structure),
        ("Python模块", check_python_imports),
        ("外部依赖", check_dependencies),
        ("目录结构", check_directories)
    ]
    
    all_passed = True
    results = []
    
    for check_name, check_func in checks:
        try:
            result = check_func()
            results.append((check_name, result))
            if not result:
                all_passed = False
        except Exception as e:
            print(f"❌ {check_name}检查失败: {e}")
            results.append((check_name, False))
            all_passed = False
    
    print("\n" + "=" * 50)
    print("📊 检查结果汇总:")
    
    for check_name, result in results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"  {check_name}: {status}")
    
    if all_passed:
        print("\n🎉 所有检查通过！系统准备就绪。")
        print("💡 现在可以运行: python main.py")
    else:
        print("\n⚠️ 部分检查失败，请根据上述提示修复问题。")
        print("💡 建议运行: python install.py")
    
    input("\n按回车键退出...")

if __name__ == "__main__":
    main()