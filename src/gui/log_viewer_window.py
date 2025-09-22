"""
日志查看器窗口
"""
import tkinter as tk
from tkinter import messagebox, filedialog
import customtkinter as ctk
import os
from pathlib import Path
from datetime import datetime
from loguru import logger
from config.settings import settings

class LogViewerWindow:
    """日志查看器窗口类"""
    
    def __init__(self, parent):
        self.parent = parent
        self.window = ctk.CTkToplevel(parent)
        self.setup_window()
        self.create_widgets()
        self.load_logs()
    
    def setup_window(self):
        """设置窗口属性"""
        self.window.title("日志查看器")
        self.window.geometry("800x600")
        self.window.resizable(True, True)
        
        # 设置为模态窗口
        self.window.transient(self.parent)
        self.window.grab_set()
        
        # 居中显示
        self.window.update_idletasks()
        x = (self.window.winfo_screenwidth() // 2) - (800 // 2)
        y = (self.window.winfo_screenheight() // 2) - (600 // 2)
        self.window.geometry(f"800x600+{x}+{y}")
    
    def create_widgets(self):
        """创建界面组件"""
        
        # 主框架
        main_frame = ctk.CTkFrame(self.window)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # 标题和控制区域
        header_frame = ctk.CTkFrame(main_frame)
        header_frame.pack(fill="x", padx=10, pady=(10, 0))
        
        # 标题
        title_label = ctk.CTkLabel(
            header_frame,
            text="系统日志",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title_label.pack(side="left", padx=20, pady=15)
        
        # 控制按钮
        button_frame = ctk.CTkFrame(header_frame)
        button_frame.pack(side="right", padx=20, pady=10)
        
        self.refresh_btn = ctk.CTkButton(
            button_frame,
            text="刷新",
            width=80,
            command=self.refresh_logs
        )
        self.refresh_btn.pack(side="left", padx=(0, 5))
        
        self.clear_btn = ctk.CTkButton(
            button_frame,
            text="清空",
            width=80,
            command=self.clear_logs
        )
        self.clear_btn.pack(side="left", padx=(0, 5))
        
        self.export_btn = ctk.CTkButton(
            button_frame,
            text="导出",
            width=80,
            command=self.export_logs
        )
        self.export_btn.pack(side="left", padx=(0, 5))
        
        # 过滤器区域
        filter_frame = ctk.CTkFrame(main_frame)
        filter_frame.pack(fill="x", padx=10, pady=10)
        
        # 日志级别过滤
        level_label = ctk.CTkLabel(filter_frame, text="日志级别:", font=ctk.CTkFont(size=12))
        level_label.pack(side="left", padx=(20, 5), pady=10)
        
        self.level_var = ctk.StringVar(value="ALL")
        self.level_combo = ctk.CTkComboBox(
            filter_frame,
            values=["ALL", "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
            variable=self.level_var,
            width=120,
            command=self.filter_logs
        )
        self.level_combo.pack(side="left", padx=(0, 20), pady=10)
        
        # 搜索框
        search_label = ctk.CTkLabel(filter_frame, text="搜索:", font=ctk.CTkFont(size=12))
        search_label.pack(side="left", padx=(20, 5), pady=10)
        
        self.search_entry = ctk.CTkEntry(
            filter_frame,
            placeholder_text="输入搜索关键词...",
            width=200
        )
        self.search_entry.pack(side="left", padx=(0, 10), pady=10)
        self.search_entry.bind("<KeyRelease>", self.on_search_change)
        
        # 日志显示区域
        log_frame = ctk.CTkFrame(main_frame)
        log_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # 日志文本框
        self.log_textbox = ctk.CTkTextbox(
            log_frame,
            font=ctk.CTkFont(family="Consolas", size=10),
            wrap="none"
        )
        self.log_textbox.pack(fill="both", expand=True, padx=10, pady=10)
        
        # 状态栏
        status_frame = ctk.CTkFrame(main_frame)
        status_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        self.status_label = ctk.CTkLabel(
            status_frame,
            text="就绪",
            font=ctk.CTkFont(size=10),
            text_color="gray"
        )
        self.status_label.pack(side="left", padx=20, pady=5)
        
        self.log_count_label = ctk.CTkLabel(
            status_frame,
            text="日志条数: 0",
            font=ctk.CTkFont(size=10),
            text_color="gray"
        )
        self.log_count_label.pack(side="right", padx=20, pady=5)
        
        # 存储原始日志数据
        self.original_logs = []
        self.filtered_logs = []
    
    def load_logs(self):
        """加载日志文件"""
        try:
            log_files = []
            logs_dir = settings.logs_dir
            
            if logs_dir.exists():
                # 查找所有日志文件
                for log_file in logs_dir.glob("*.log"):
                    log_files.append(log_file)
            
            # 按修改时间排序，最新的在前
            log_files.sort(key=lambda x: x.stat().st_mtime, reverse=True)
            
            self.original_logs = []
            
            # 读取日志文件内容
            for log_file in log_files[:5]:  # 只读取最近的5个日志文件
                try:
                    with open(log_file, 'r', encoding='utf-8') as f:
                        lines = f.readlines()
                        for line in lines:
                            if line.strip():
                                self.original_logs.append(line.strip())
                except Exception as e:
                    logger.error(f"读取日志文件失败 {log_file}: {e}")
            
            # 如果没有日志文件，显示默认信息
            if not self.original_logs:
                self.original_logs = [
                    f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | INFO | 系统启动",
                    f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | INFO | 日志系统初始化完成"
                ]
            
            self.filtered_logs = self.original_logs.copy()
            self.display_logs()
            self.status_label.configure(text="日志加载完成")
            
        except Exception as e:
            logger.error(f"加载日志失败: {e}")
            self.status_label.configure(text=f"加载日志失败: {e}")
    
    def display_logs(self):
        """显示日志"""
        self.log_textbox.delete("1.0", "end")
        
        for log_line in self.filtered_logs:
            # 根据日志级别设置颜色
            if "ERROR" in log_line or "CRITICAL" in log_line:
                color = "red"
            elif "WARNING" in log_line:
                color = "orange"
            elif "INFO" in log_line:
                color = "blue"
            elif "DEBUG" in log_line:
                color = "gray"
            else:
                color = "black"
            
            self.log_textbox.insert("end", log_line + "\n")
        
        # 滚动到底部
        self.log_textbox.see("end")
        
        # 更新日志计数
        self.log_count_label.configure(text=f"日志条数: {len(self.filtered_logs)}")
    
    def filter_logs(self, *args):
        """过滤日志"""
        level_filter = self.level_var.get()
        search_text = self.search_entry.get().lower()
        
        self.filtered_logs = []
        
        for log_line in self.original_logs:
            # 级别过滤
            if level_filter != "ALL":
                if level_filter not in log_line:
                    continue
            
            # 搜索过滤
            if search_text and search_text not in log_line.lower():
                continue
            
            self.filtered_logs.append(log_line)
        
        self.display_logs()
        self.status_label.configure(text=f"过滤完成，显示 {len(self.filtered_logs)} 条日志")
    
    def on_search_change(self, event):
        """搜索框内容变化"""
        # 延迟过滤，避免频繁更新
        self.window.after(300, self.filter_logs)
    
    def refresh_logs(self):
        """刷新日志"""
        self.status_label.configure(text="正在刷新日志...")
        self.load_logs()
    
    def clear_logs(self):
        """清空日志"""
        if messagebox.askyesno("确认", "确定要清空所有日志吗？这将删除日志文件！"):
            try:
                logs_dir = settings.logs_dir
                if logs_dir.exists():
                    for log_file in logs_dir.glob("*.log"):
                        log_file.unlink()
                
                self.original_logs = []
                self.filtered_logs = []
                self.display_logs()
                self.status_label.configure(text="日志已清空")
                messagebox.showinfo("成功", "日志已清空")
                
            except Exception as e:
                logger.error(f"清空日志失败: {e}")
                messagebox.showerror("错误", f"清空日志失败: {e}")
    
    def export_logs(self):
        """导出日志"""
        if not self.filtered_logs:
            messagebox.showwarning("警告", "没有日志可导出")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="导出日志",
            defaultextension=".txt",
            filetypes=[("文本文件", "*.txt"), ("所有文件", "*.*")],
            initialname=f"logs_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(f"# AI自动学习助手日志导出\n")
                    f.write(f"# 导出时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write(f"# 日志条数: {len(self.filtered_logs)}\n")
                    f.write(f"# 过滤条件: 级别={self.level_var.get()}, 搜索='{self.search_entry.get()}'\n\n")
                    
                    for log_line in self.filtered_logs:
                        f.write(log_line + "\n")
                
                messagebox.showinfo("成功", f"日志已导出到: {file_path}")
                self.status_label.configure(text=f"日志已导出: {file_path}")
                
            except Exception as e:
                logger.error(f"导出日志失败: {e}")
                messagebox.showerror("错误", f"导出日志失败: {e}")