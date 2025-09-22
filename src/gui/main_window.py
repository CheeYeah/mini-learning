"""
主窗口GUI - 使用CustomTkinter构建现代化界面
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import customtkinter as ctk
import webview
import asyncio
import threading
from typing import Optional, Dict, Any
from loguru import logger
from config.settings import settings
from src.core.browser_controller import browser_controller
from src.ai.client import ai_client

# 设置CustomTkinter主题
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class MainWindow:
    """主窗口类"""
    
    def __init__(self):
        self.root = ctk.CTk()
        self.setup_window()
        
        # 状态变量
        self.current_url = ""
        self.learning_status = "stopped"  # stopped, learning, paused
        self.progress_text = ""
        
        # 异步事件循环
        self.loop = None
        self.loop_thread = None
        
        # 创建界面
        self.create_widgets()
        self.setup_layout()
        
        # 启动异步事件循环
        self.start_async_loop()
    
    def setup_window(self):
        """设置窗口属性"""
        self.root.title(settings.app_name)
        self.root.geometry(f"{settings.window_width}x{settings.window_height}")
        self.root.minsize(settings.min_width, settings.min_height)
        
        # 设置窗口图标（如果有的话）
        try:
            self.root.iconbitmap("assets/icon.ico")
        except:
            pass
    
    def create_widgets(self):
        """创建界面组件"""
        
        # 主框架
        self.main_frame = ctk.CTkFrame(self.root)
        self.main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # 左侧浏览器区域
        self.browser_frame = ctk.CTkFrame(self.main_frame)
        self.browser_frame.pack(side="left", fill="both", expand=True, padx=(0, 5))
        
        # 浏览器标题
        self.browser_title = ctk.CTkLabel(
            self.browser_frame, 
            text="内嵌浏览器", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.browser_title.pack(pady=(10, 5))
        
        # URL输入框
        self.url_frame = ctk.CTkFrame(self.browser_frame)
        self.url_frame.pack(fill="x", padx=10, pady=5)
        
        self.url_entry = ctk.CTkEntry(
            self.url_frame,
            placeholder_text="请输入课程链接...",
            font=ctk.CTkFont(size=12)
        )
        self.url_entry.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        self.navigate_btn = ctk.CTkButton(
            self.url_frame,
            text="打开",
            width=60,
            command=self.navigate_to_url
        )
        self.navigate_btn.pack(side="right")
        
        # 浏览器容器（这里用一个占位框架）
        self.browser_container = ctk.CTkFrame(self.browser_frame, fg_color="white")
        self.browser_container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # 浏览器状态标签
        self.browser_status = ctk.CTkLabel(
            self.browser_container,
            text="请输入课程链接并点击打开",
            font=ctk.CTkFont(size=14),
            text_color="gray"
        )
        self.browser_status.pack(expand=True)
        
        # 右侧控制区域
        self.control_frame = ctk.CTkFrame(self.main_frame)
        self.control_frame.pack(side="right", fill="y", padx=(5, 0))
        
        # 控制区域标题
        self.control_title = ctk.CTkLabel(
            self.control_frame,
            text="学习控制",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.control_title.pack(pady=(20, 10))
        
        # 控制按钮
        self.start_btn = ctk.CTkButton(
            self.control_frame,
            text="开始学习",
            width=150,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.start_learning
        )
        self.start_btn.pack(pady=10)
        
        self.pause_btn = ctk.CTkButton(
            self.control_frame,
            text="暂停学习",
            width=150,
            height=40,
            font=ctk.CTkFont(size=14),
            command=self.pause_learning,
            state="disabled"
        )
        self.pause_btn.pack(pady=5)
        
        self.resume_btn = ctk.CTkButton(
            self.control_frame,
            text="继续学习",
            width=150,
            height=40,
            font=ctk.CTkFont(size=14),
            command=self.resume_learning,
            state="disabled"
        )
        self.resume_btn.pack(pady=5)
        
        self.stop_btn = ctk.CTkButton(
            self.control_frame,
            text="完成学习",
            width=150,
            height=40,
            font=ctk.CTkFont(size=14),
            command=self.stop_learning,
            state="disabled"
        )
        self.stop_btn.pack(pady=5)
        
        # 状态显示区域
        self.status_frame = ctk.CTkFrame(self.control_frame)
        self.status_frame.pack(fill="x", padx=10, pady=20)
        
        self.status_label = ctk.CTkLabel(
            self.status_frame,
            text="状态信息",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        self.status_label.pack(pady=(10, 5))
        
        self.status_text = ctk.CTkTextbox(
            self.status_frame,
            width=200,
            height=150,
            font=ctk.CTkFont(size=10)
        )
        self.status_text.pack(padx=10, pady=(0, 10))
        
        # 进度显示
        self.progress_label = ctk.CTkLabel(
            self.control_frame,
            text="学习进度",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        self.progress_label.pack(pady=(10, 5))
        
        self.progress_bar = ctk.CTkProgressBar(self.control_frame, width=200)
        self.progress_bar.pack(pady=5)
        self.progress_bar.set(0)
        
        self.progress_text_label = ctk.CTkLabel(
            self.control_frame,
            text="0%",
            font=ctk.CTkFont(size=10)
        )
        self.progress_text_label.pack(pady=5)
        
        # 功能按钮区域
        self.function_frame = ctk.CTkFrame(self.control_frame)
        self.function_frame.pack(fill="x", padx=10, pady=20)
        
        self.config_btn = ctk.CTkButton(
            self.function_frame,
            text="AI配置",
            width=120,
            command=self.open_ai_config
        )
        self.config_btn.pack(pady=5)
        
        self.batch_btn = ctk.CTkButton(
            self.function_frame,
            text="批量学习",
            width=120,
            command=self.open_batch_learning
        )
        self.batch_btn.pack(pady=5)
        
        self.log_btn = ctk.CTkButton(
            self.function_frame,
            text="查看日志",
            width=120,
            command=self.open_log_viewer
        )
        self.log_btn.pack(pady=5)
    
    def setup_layout(self):
        """设置布局"""
        # 设置浏览器区域和控制区域的比例
        self.browser_frame.configure(width=int(settings.window_width * 0.7))
        self.control_frame.configure(width=int(settings.window_width * 0.3))
    
    def start_async_loop(self):
        """启动异步事件循环"""
        def run_loop():
            self.loop = asyncio.new_event_loop()
            asyncio.set_event_loop(self.loop)
            self.loop.run_forever()
        
        self.loop_thread = threading.Thread(target=run_loop, daemon=True)
        self.loop_thread.start()
        
        # 等待循环启动
        while self.loop is None:
            threading.Event().wait(0.1)
        
        # 初始化浏览器控制器
        asyncio.run_coroutine_threadsafe(self.init_browser_controller(), self.loop)
    
    async def init_browser_controller(self):
        """初始化浏览器控制器"""
        try:
            # 设置回调函数
            browser_controller.on_status_change = self.on_status_change
            browser_controller.on_progress_update = self.on_progress_update
            
            # 初始化浏览器
            success = await browser_controller.initialize()
            if success:
                self.update_status("浏览器初始化成功")
            else:
                self.update_status("浏览器初始化失败")
                
        except Exception as e:
            logger.error(f"初始化浏览器控制器失败: {e}")
            self.update_status(f"初始化失败: {e}")
    
    def navigate_to_url(self):
        """导航到URL"""
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showwarning("警告", "请输入有效的URL")
            return
        
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        self.current_url = url
        self.update_status(f"正在打开: {url}")
        
        # 异步导航
        asyncio.run_coroutine_threadsafe(
            self._async_navigate(url), 
            self.loop
        )
    
    async def _async_navigate(self, url: str):
        """异步导航"""
        try:
            success = await browser_controller.navigate_to_url(url)
            if success:
                self.update_status(f"成功打开: {url}")
                self.browser_status.configure(text=f"当前页面: {url}")
            else:
                self.update_status(f"打开失败: {url}")
        except Exception as e:
            logger.error(f"导航失败: {e}")
            self.update_status(f"导航失败: {e}")
    
    def start_learning(self):
        """开始学习"""
        if not self.current_url:
            messagebox.showwarning("警告", "请先打开一个课程页面")
            return
        
        if not ai_client.client:
            messagebox.showwarning("警告", "请先配置AI模型")
            self.open_ai_config()
            return
        
        self.learning_status = "learning"
        self.update_button_states()
        self.update_status("开始学习...")
        
        # 异步开始学习
        asyncio.run_coroutine_threadsafe(
            browser_controller.start_learning(),
            self.loop
        )
    
    def pause_learning(self):
        """暂停学习"""
        self.learning_status = "paused"
        self.update_button_states()
        
        asyncio.run_coroutine_threadsafe(
            browser_controller.pause_learning(),
            self.loop
        )
    
    def resume_learning(self):
        """继续学习"""
        self.learning_status = "learning"
        self.update_button_states()
        
        asyncio.run_coroutine_threadsafe(
            browser_controller.resume_learning(),
            self.loop
        )
    
    def stop_learning(self):
        """停止学习"""
        self.learning_status = "stopped"
        self.update_button_states()
        self.progress_bar.set(0)
        self.progress_text_label.configure(text="0%")
        
        asyncio.run_coroutine_threadsafe(
            browser_controller.stop_learning(),
            self.loop
        )
    
    def update_button_states(self):
        """更新按钮状态"""
        if self.learning_status == "stopped":
            self.start_btn.configure(state="normal")
            self.pause_btn.configure(state="disabled")
            self.resume_btn.configure(state="disabled")
            self.stop_btn.configure(state="disabled")
        elif self.learning_status == "learning":
            self.start_btn.configure(state="disabled")
            self.pause_btn.configure(state="normal")
            self.resume_btn.configure(state="disabled")
            self.stop_btn.configure(state="normal")
        elif self.learning_status == "paused":
            self.start_btn.configure(state="disabled")
            self.pause_btn.configure(state="disabled")
            self.resume_btn.configure(state="normal")
            self.stop_btn.configure(state="normal")
    
    def on_status_change(self, status: str, message: str):
        """状态变化回调"""
        self.learning_status = status
        self.root.after(0, lambda: self.update_button_states())
        self.root.after(0, lambda: self.update_status(message))
    
    def on_progress_update(self, progress_text: str):
        """进度更新回调"""
        self.progress_text = progress_text
        self.root.after(0, lambda: self.update_progress(progress_text))
    
    def update_status(self, message: str):
        """更新状态显示"""
        self.status_text.insert("end", f"{message}\n")
        self.status_text.see("end")
        logger.info(message)
    
    def update_progress(self, progress_text: str):
        """更新进度显示"""
        self.progress_text_label.configure(text=progress_text)
        
        # 尝试从文本中提取百分比
        try:
            if "%" in progress_text:
                percent_str = progress_text.split("%")[0].split()[-1]
                percent = float(percent_str) / 100
                self.progress_bar.set(percent)
        except:
            pass
    
    def open_ai_config(self):
        """打开AI配置窗口"""
        from src.gui.ai_config_window import AIConfigWindow
        config_window = AIConfigWindow(self.root)
    
    def open_batch_learning(self):
        """打开批量学习窗口"""
        from src.gui.batch_learning_window import BatchLearningWindow
        batch_window = BatchLearningWindow(self.root)
    
    def open_log_viewer(self):
        """打开日志查看器"""
        from src.gui.log_viewer_window import LogViewerWindow
        log_window = LogViewerWindow(self.root)
    
    def run(self):
        """运行主窗口"""
        try:
            self.root.mainloop()
        finally:
            # 清理资源
            if self.loop and self.loop.is_running():
                asyncio.run_coroutine_threadsafe(
                    browser_controller.close(),
                    self.loop
                )
                self.loop.call_soon_threadsafe(self.loop.stop)

def main():
    """主函数"""
    app = MainWindow()
    app.run()

if __name__ == "__main__":
    main()