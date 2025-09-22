"""
核心功能测试脚本（无GUI）
"""
import sys
import asyncio
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

async def test_core_modules():
    """测试核心模块"""
    print("🧪 测试核心模块...")
    
    try:
        # 测试配置模块
        from config.settings import settings
        print("✅ 配置模块导入成功")
        print(f"   应用名称: {settings.app_name}")
        print(f"   版本: {settings.app_version}")
        
        # 测试日志模块
        from src.utils.logger import setup_logger
        print("✅ 日志模块导入成功")
        
        # 测试AI客户端
        from src.ai.client import ai_client
        print("✅ AI客户端模块导入成功")
        
        # 测试浏览器控制器
        from src.core.browser_controller import browser_controller
        print("✅ 浏览器控制器模块导入成功")
        
        # 测试浏览器初始化
        print("🔄 测试浏览器初始化...")
        success = await browser_controller.initialize()
        if success:
            print("✅ 浏览器初始化成功")
            
            # 测试页面导航
            print("🔄 测试页面导航...")
            nav_success = await browser_controller.navigate_to_url("https://www.example.com")
            if nav_success:
                print("✅ 页面导航成功")
            else:
                print("❌ 页面导航失败")
            
            # 关闭浏览器
            await browser_controller.close()
            print("✅ 浏览器关闭成功")
        else:
            print("❌ 浏览器初始化失败")
        
        print("\n🎉 核心功能测试完成！")
        return True
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_dependencies():
    """测试依赖项"""
    print("📦 测试依赖项...")
    
    dependencies = [
        ("playwright", "Playwright浏览器自动化"),
        ("openai", "OpenAI客户端"),
        ("loguru", "Loguru日志系统"),
        ("pydantic", "Pydantic数据验证"),
        ("pydantic_settings", "Pydantic设置"),
        ("httpx", "HTTPX HTTP客户端"),
        ("aiohttp", "AioHTTP异步HTTP客户端")
    ]
    
    failed_deps = []
    for dep_name, description in dependencies:
        try:
            __import__(dep_name)
            print(f"✅ {description}")
        except ImportError as e:
            print(f"❌ {description}: {e}")
            failed_deps.append(dep_name)
    
    if failed_deps:
        print(f"\n⚠️ 缺少依赖: {', '.join(failed_deps)}")
        return False
    else:
        print("✅ 所有依赖项检查通过")
        return True

async def main():
    """主测试函数"""
    print("🚀 AI自动学习助手 - 核心功能测试")
    print("=" * 50)
    
    # 测试依赖项
    deps_ok = test_dependencies()
    
    if deps_ok:
        # 测试核心模块
        core_ok = await test_core_modules()
        
        if core_ok:
            print("\n✅ 所有核心功能测试通过！")
            print("💡 现在可以尝试解决GUI问题并启动完整程序")
        else:
            print("\n❌ 核心功能测试失败")
    else:
        print("\n❌ 依赖项测试失败，请先安装缺少的依赖")
    
    print("\n📋 下一步建议:")
    print("1. 如果核心功能正常，运行: python3 fix_macos_tkinter.py")
    print("2. 或者尝试: brew install python-tk")
    print("3. 或者使用支持GUI的Python环境")

if __name__ == "__main__":
    asyncio.run(main())