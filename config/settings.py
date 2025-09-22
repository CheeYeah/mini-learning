"""
应用程序配置设置
"""
import os
from pathlib import Path
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field

class AppSettings(BaseSettings):
    """应用程序设置"""
    
    model_config = {"extra": "ignore"}  # 忽略额外字段
    
    # 应用基本信息
    app_name: str = "AI自动学习助手"
    app_version: str = "1.0.0"
    
    # 窗口设置
    window_width: int = 1400
    window_height: int = 900
    min_width: int = 1200
    min_height: int = 700
    
    # 浏览器设置
    browser_width: int = 700
    browser_height: int = 800
    headless: bool = False
    
    # AI模型设置
    model_type: str = "openai"
    base_url: str = "https://api.openai.com/v1"
    api_key: Optional[str] = None
    model_name: str = "gpt-4"
    max_tokens: int = 2000
    temperature: float = 0.7
    
    # 学习设置
    auto_scroll_delay: float = 2.0  # 自动滚动延迟（秒）
    video_check_interval: float = 5.0  # 视频检查间隔（秒）
    page_load_timeout: int = 30  # 页面加载超时（秒）
    
    # 文件路径
    config_dir: Path = Path("config")
    logs_dir: Path = Path("logs")
    data_dir: Path = Path("data")
    
    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "extra": "ignore"
    }

# 全局设置实例
settings = AppSettings()

# 确保目录存在
for directory in [settings.config_dir, settings.logs_dir, settings.data_dir]:
    directory.mkdir(exist_ok=True)