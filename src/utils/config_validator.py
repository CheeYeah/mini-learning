"""
配置验证工具
"""
import json
from pathlib import Path
from typing import Dict, Any, Optional
from loguru import logger
from config.settings import settings

class ConfigValidator:
    """配置验证器"""
    
    @staticmethod
    def validate_ai_config() -> Dict[str, Any]:
        """验证AI配置"""
        config_file = settings.config_dir / "ai_config.json"
        
        if not config_file.exists():
            return {
                "valid": False,
                "error": "AI配置文件不存在",
                "suggestion": "请在程序中点击'AI配置'按钮进行配置"
            }
        
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            required_fields = ["base_url", "api_key", "model_name"]
            missing_fields = []
            
            for field in required_fields:
                if not config.get(field):
                    missing_fields.append(field)
            
            if missing_fields:
                return {
                    "valid": False,
                    "error": f"缺少必要配置项: {', '.join(missing_fields)}",
                    "suggestion": "请完善AI配置信息"
                }
            
            return {
                "valid": True,
                "config": config,
                "message": "AI配置验证通过"
            }
            
        except Exception as e:
            return {
                "valid": False,
                "error": f"配置文件读取失败: {e}",
                "suggestion": "请检查配置文件格式"
            }
    
    @staticmethod
    def validate_environment() -> Dict[str, Any]:
        """验证运行环境"""
        issues = []
        
        # 检查必要目录
        required_dirs = [settings.config_dir, settings.logs_dir, settings.data_dir]
        for directory in required_dirs:
            if not directory.exists():
                try:
                    directory.mkdir(parents=True, exist_ok=True)
                    logger.info(f"创建目录: {directory}")
                except Exception as e:
                    issues.append(f"无法创建目录 {directory}: {e}")
        
        # 检查依赖项
        try:
            import customtkinter
            import playwright
            import openai
        except ImportError as e:
            issues.append(f"缺少依赖项: {e}")
        
        if issues:
            return {
                "valid": False,
                "issues": issues,
                "suggestion": "请运行 python install.py 修复环境问题"
            }
        
        return {
            "valid": True,
            "message": "环境验证通过"
        }
    
    @staticmethod
    def get_system_info() -> Dict[str, Any]:
        """获取系统信息"""
        import platform
        import sys
        
        return {
            "platform": platform.system(),
            "platform_version": platform.version(),
            "python_version": f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}",
            "architecture": platform.machine(),
            "app_version": settings.app_version
        }

# 全局配置验证器实例
config_validator = ConfigValidator()