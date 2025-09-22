"""
批量学习窗口
"""
import tkinter as tk
from tkinter import messagebox, filedialog
import customtkinter as ctk
import asyncio
import threading
from typing import List
from loguru import logger
from src.core.browser_controller import browser_controller

class BatchLearningWindow:
    """批量学习窗口类"""
    
    def __init__(self, parent):
        self.parent = parent
        self.window = ctk.CTkToplevel(parent)
        self.setup_window()
        self.create_widgets()
        
        # 状态变量
        self.course_urls: List[str] = []
        self.current_index = 0
        self.is_running = False
        
    def setup_window(self):
        """设置窗口属性"""
        self.window.title("批量学习配置")
        self.window.geometry("700x500")
        self.window.resizable(True, True)
        
        # 设置为模态窗口
        self.window.transient(self.parent)
        self.window.grab_set()
        
        # 居中显示
        self.window.update_idletasks()
        x = (self.window.winfo_screenwidth() // 2) - (700 // 2)
        y = (self.window.winfo_screenheight() // 2) - (500 // 2)
        self.window.geometry(f"700x500+{x}+{y}")
    
    def create_widgets(self):
        """创建界面组件"""
        
        # 主框架
        main_frame = ctk.CTkFrame(self.window)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # 标题
        title_label = ctk.CTkLabel(
            main_frame,
            text="批量学习配置",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title_label.pack(pady=(10, 20))
        
        # 课程链接输入区域
        input_frame = ctk.CTkFrame(main_frame)
        input_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # 输入说明
        input_label = ctk.CTkLabel(
            input_frame,
            text="课程链接列表（每行一个链接）:",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        input_label.pack(anchor="w", padx=20, pady=(20, 10))
        
        # 文本输入框
        self.urls_textbox = ctk.CTkTextbox(
            input_frame,
            width=600,
            height=200,
            font=ctk.CTkFont(size=11)
        )
        self.urls_textbox.pack(padx=20, pady=(0, 10))
        
        # 文件操作按钮
        file_frame = ctk.CTkFrame(input_frame)
        file_frame.pack(fill="x", padx=20, pady=10)
        
        self.load_file_btn = ctk.CTkButton(
            file_frame,
            text="从文件加载",
            width=100,
            command=self.load_from_file
        )
        self.load_file_btn.pack(side="left", padx=(0, 10))
        
        self.save_file_btn = ctk.CTkButton(
            file_frame,
            text="保存到文件",
            width=100,
            command=self.save_to_file
        )
        self.save_file_btn.pack(side="left", padx=(0, 10))
        
        self.clear_btn = ctk.CTkButton(
            file_frame,
            text="清空",
            width=80,
            command=self.clear_urls
        )
        self.clear_btn.pack(side="right")
        
        # 控制区域
        control_frame = ctk.CTkFrame(main_frame)
        control_frame.pack(fill="x", padx=10, pady=10)
        
        # 进度显示
        progress_frame = ctk.CTkFrame(control_frame)
        progress_frame.pack(fill="x", padx=20, pady=20)
        
        self.progress_label = ctk.CTkLabel(
            progress_frame,
            text="批量学习进度",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        self.progress_label.pack(pady=(10, 5))
        
        self.progress_bar = ctk.CTkProgressBar(progress_frame, width=400)
        self.progress_bar.pack(pady=5)
        self.progress_bar.set(0)
        
        self.progress_text = ctk.CTkLabel(
            progress_frame,
            text="0 / 0",
            font=ctk.CTkFont(size=10)
        )
        self.progress_text.pack(pady=(5, 10))
        
        # 当前学习状态
        self.current_status = ctk.CTkLabel(
            progress_frame,
            text="等待开始...",
            font=ctk.CTkFont(size=10),
            text_color="gray"
        )
        self.current_status.pack(pady=5)
        
        # 控制按钮
        button_frame = ctk.CTkFrame(control_frame)
        button_frame.pack(fill="x", padx=20, pady=10)
        
        self.start_batch_btn = ctk.CTkButton(
            button_frame,
            text="开始批量学习",
            width=120,
            command=self.start_batch_learning
        )
        self.start_batch_btn.pack(side="left", padx=(0, 10))
        
        self.pause_batch_btn = ctk.CTkButton(
            button_frame,
            text="暂停",
            width=80,
            command=self.pause_batch_learning,
            state="disabled"
        )
        self.pause_batch_btn.pack(side="left", padx=(0, 10))
        
        self.stop_batch_btn = ctk.CTkButton(
            button_frame,
            text="停止",
            width=80,
            command=self.stop_batch_learning,
            state="disabled"
        )
        self.stop_batch_btn.pack(side="left", padx=(0, 10))
        
        self.close_btn = ctk.CTkButton(
            button_frame,
            text="关闭",
            width=80,
            command=self.close_window
        )
        self.close_btn.pack(side="right")
    
    def load_from_file(self):
        """从文件加载课程链接"""
        file_path = filedialog.askopenfilename(
            title="选择课程链接文件",
            filetypes=[("文本文件", "*.txt"), ("所有文件", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                self.urls_textbox.delete("1.0", "end")
                self.urls_textbox.insert("1.0", content)
                
                messagebox.showinfo("成功", "课程链接加载成功！")
                logger.info(f"从文件加载课程链接: {file_path}")
                
            except Exception as e:
                logger.error(f"加载文件失败: {e}")
                messagebox.showerror("错误", f"加载文件失败: {e}")
    
    def save_to_file(self):
        """保存课程链接到文件"""
        content = self.urls_textbox.get("1.0", "end").strip()
        if not content:
            messagebox.showwarning("警告", "没有内容可保存")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="保存课程链接",
            defaultextension=".txt",
            filetypes=[("文本文件", "*.txt"), ("所有文件", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                messagebox.showinfo("成功", "课程链接保存成功！")
                logger.info(f"保存课程链接到文件: {file_path}")
                
            except Exception as e:
                logger.error(f"保存文件失败: {e}")
                messagebox.showerror("错误", f"保存文件失败: {e}")
    
    def clear_urls(self):
        """清空课程链接"""
        if messagebox.askyesno("确认", "确定要清空所有课程链接吗？"):
            self.urls_textbox.delete("1.0", "end")
    
    def parse_urls(self) -> List[str]:
        """解析课程链接"""
        content = self.urls_textbox.get("1.0", "end").strip()
        if not content:
            return []
        
        urls = []
        for line in content.split('\n'):
            line = line.strip()
            if line and not line.startswith('#'):  # 忽略空行和注释行
                if not line.startswith(('http://', 'https://')):
                    line = 'https://' + line
                urls.append(line)
        
        return urls
    
    def start_batch_learning(self):
        """开始批量学习"""
        self.course_urls = self.parse_urls()
        
        if not self.course_urls:
            messagebox.showwarning("警告", "请输入至少一个课程链接")
            return
        
        if messagebox.askyesno("确认", f"确定要开始批量学习 {len(self.course_urls)} 个课程吗？"):
            self.is_running = True
            self.current_index = 0
            self.update_button_states()
            self.update_progress()
            
            # 在新线程中运行批量学习
            threading.Thread(target=self.run_batch_learning, daemon=True).start()
    
    def pause_batch_learning(self):
        """暂停批量学习"""
        self.is_running = False
        self.update_button_states()
        self.current_status.configure(text="已暂停")
    
    def stop_batch_learning(self):
        """停止批量学习"""
        if messagebox.askyesno("确认", "确定要停止批量学习吗？"):
            self.is_running = False
            self.current_index = 0
            self.update_button_states()
            self.update_progress()
            self.current_status.configure(text="已停止")
    
    def run_batch_learning(self):
        """运行批量学习"""
        try:
            for i, url in enumerate(self.course_urls):
                if not self.is_running:
                    break
                
                self.current_index = i
                self.window.after(0, self.update_progress)
                self.window.after(0, lambda u=url: self.current_status.configure(text=f"正在学习: {u}"))
                
                # 导航到课程页面
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                
                try:
                    # 导航到URL
                    success = loop.run_until_complete(browser_controller.navigate_to_url(url))
                    if not success:
                        logger.error(f"导航到课程失败: {url}")
                        continue
                    
                    # 开始学习
                    success = loop.run_until_complete(browser_controller.start_learning())
                    if not success:
                        logger.error(f"开始学习失败: {url}")
                        continue
                    
                    # 等待学习完成（这里需要实现更复杂的完成检测逻辑）
                    while browser_controller.is_learning and self.is_running:
                        asyncio.sleep(1)
                    
                    logger.info(f"课程学习完成: {url}")
                    
                except Exception as e:
                    logger.error(f"学习课程失败 {url}: {e}")
                    continue
                finally:
                    loop.close()
            
            # 批量学习完成
            if self.is_running:
                self.current_index = len(self.course_urls)
                self.window.after(0, self.update_progress)
                self.window.after(0, lambda: self.current_status.configure(text="批量学习完成！"))
                self.window.after(0, lambda: messagebox.showinfo("完成", "批量学习已完成！"))
            
            self.is_running = False
            self.window.after(0, self.update_button_states)
            
        except Exception as e:
            logger.error(f"批量学习失败: {e}")
            self.window.after(0, lambda: messagebox.showerror("错误", f"批量学习失败: {e}"))
            self.is_running = False
            self.window.after(0, self.update_button_states)
    
    def update_button_states(self):
        """更新按钮状态"""
        if self.is_running:
            self.start_batch_btn.configure(state="disabled")
            self.pause_batch_btn.configure(state="normal")
            self.stop_batch_btn.configure(state="normal")
        else:
            self.start_batch_btn.configure(state="normal")
            self.pause_batch_btn.configure(state="disabled")
            self.stop_batch_btn.configure(state="disabled")
    
    def update_progress(self):
        """更新进度显示"""
        total = len(self.course_urls)
        current = self.current_index
        
        if total > 0:
            progress = current / total
            self.progress_bar.set(progress)
            self.progress_text.configure(text=f"{current} / {total}")
        else:
            self.progress_bar.set(0)
            self.progress_text.configure(text="0 / 0")
    
    def close_window(self):
        """关闭窗口"""
        if self.is_running:
            if messagebox.askyesno("确认", "批量学习正在进行中，确定要关闭窗口吗？"):
                self.is_running = False
                self.window.destroy()
        else:
            self.window.destroy()