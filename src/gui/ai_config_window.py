"""
AI配置窗口
"""
import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
import json
from pathlib import Path
from loguru import logger
from config.settings import settings
from src.ai.client import ai_client

class AIConfigWindow:
    """AI配置窗口类"""
    
    def __init__(self, parent):
        self.parent = parent
        self.window = ctk.CTkToplevel(parent)
        self.setup_window()
        self.create_widgets()
        self.load_config()
    
    def setup_window(self):
        """设置窗口属性"""
        self.window.title("AI模型配置")
        self.window.geometry("500x400")
        self.window.resizable(False, False)
        
        # 设置为模态窗口
        self.window.transient(self.parent)
        self.window.grab_set()
        
        # 居中显示
        self.window.update_idletasks()
        x = (self.window.winfo_screenwidth() // 2) - (500 // 2)
        y = (self.window.winfo_screenheight() // 2) - (400 // 2)
        self.window.geometry(f"500x400+{x}+{y}")
    
    def create_widgets(self):
        """创建界面组件"""
        
        # 主框架
        main_frame = ctk.CTkFrame(self.window)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # 标题
        title_label = ctk.CTkLabel(
            main_frame,
            text="AI模型配置",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title_label.pack(pady=(10, 20))
        
        # 配置表单
        form_frame = ctk.CTkFrame(main_frame)
        form_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # 模型类型
        type_label = ctk.CTkLabel(form_frame, text="模型类型:", font=ctk.CTkFont(size=12))
        type_label.pack(anchor="w", padx=20, pady=(20, 5))
        
        self.model_type_var = ctk.StringVar(value="openai")
        self.model_type_combo = ctk.CTkComboBox(
            form_frame,
            values=["openai", "azure", "claude", "gemini", "custom"],
            variable=self.model_type_var,
            width=400
        )
        self.model_type_combo.pack(padx=20, pady=(0, 10))
        
        # Base URL
        url_label = ctk.CTkLabel(form_frame, text="Base URL:", font=ctk.CTkFont(size=12))
        url_label.pack(anchor="w", padx=20, pady=(10, 5))
        
        self.base_url_entry = ctk.CTkEntry(
            form_frame,
            placeholder_text="https://api.openai.com/v1",
            width=400
        )
        self.base_url_entry.pack(padx=20, pady=(0, 10))
        
        # API Key
        key_label = ctk.CTkLabel(form_frame, text="API Key:", font=ctk.CTkFont(size=12))
        key_label.pack(anchor="w", padx=20, pady=(10, 5))
        
        self.api_key_entry = ctk.CTkEntry(
            form_frame,
            placeholder_text="请输入API Key",
            show="*",
            width=400
        )
        self.api_key_entry.pack(padx=20, pady=(0, 10))
        
        # 模型名称
        model_label = ctk.CTkLabel(form_frame, text="模型名称:", font=ctk.CTkFont(size=12))
        model_label.pack(anchor="w", padx=20, pady=(10, 5))
        
        self.model_name_entry = ctk.CTkEntry(
            form_frame,
            placeholder_text="gpt-4",
            width=400
        )
        self.model_name_entry.pack(padx=20, pady=(0, 10))
        
        # 按钮区域
        button_frame = ctk.CTkFrame(main_frame)
        button_frame.pack(fill="x", padx=10, pady=10)
        
        # 测试连接按钮
        self.test_btn = ctk.CTkButton(
            button_frame,
            text="测试连接",
            width=100,
            command=self.test_connection
        )
        self.test_btn.pack(side="left", padx=20, pady=10)
        
        # 保存按钮
        self.save_btn = ctk.CTkButton(
            button_frame,
            text="保存配置",
            width=100,
            command=self.save_config
        )
        self.save_btn.pack(side="right", padx=20, pady=10)
        
        # 状态标签
        self.status_label = ctk.CTkLabel(
            main_frame,
            text="请配置AI模型参数",
            font=ctk.CTkFont(size=10),
            text_color="gray"
        )
        self.status_label.pack(pady=10)
    
    def load_config(self):
        """加载配置"""
        config_file = settings.config_dir / "ai_config.json"
        
        if config_file.exists():
            try:
                with open(config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                
                self.model_type_var.set(config.get("model_type", "openai"))
                self.base_url_entry.insert(0, config.get("base_url", "https://api.openai.com/v1"))
                self.api_key_entry.insert(0, config.get("api_key", ""))
                self.model_name_entry.insert(0, config.get("model_name", "gpt-4"))
                
                logger.info("AI配置加载成功")
                
            except Exception as e:
                logger.error(f"加载AI配置失败: {e}")
        else:
            # 使用默认配置
            self.base_url_entry.insert(0, settings.base_url)
            self.model_name_entry.insert(0, settings.model_name)
    
    def test_connection(self):
        """测试连接"""
        base_url = self.base_url_entry.get().strip()
        api_key = self.api_key_entry.get().strip()
        model_name = self.model_name_entry.get().strip()
        
        if not base_url or not api_key:
            messagebox.showwarning("警告", "请填写Base URL和API Key")
            return
        
        self.test_btn.configure(state="disabled", text="测试中...")
        self.status_label.configure(text="正在测试连接...")
        
        try:
            # 配置AI客户端
            success = ai_client.configure(base_url, api_key, model_name)
            
            if success:
                self.status_label.configure(text="连接测试成功！", text_color="green")
                messagebox.showinfo("成功", "AI模型连接测试成功！")
            else:
                self.status_label.configure(text="连接测试失败", text_color="red")
                messagebox.showerror("错误", "AI模型连接测试失败，请检查配置")
                
        except Exception as e:
            logger.error(f"连接测试失败: {e}")
            self.status_label.configure(text=f"连接测试失败: {e}", text_color="red")
            messagebox.showerror("错误", f"连接测试失败: {e}")
        
        finally:
            self.test_btn.configure(state="normal", text="测试连接")
    
    def save_config(self):
        """保存配置"""
        model_type = self.model_type_var.get()
        base_url = self.base_url_entry.get().strip()
        api_key = self.api_key_entry.get().strip()
        model_name = self.model_name_entry.get().strip()
        
        if not base_url or not api_key:
            messagebox.showwarning("警告", "请填写Base URL和API Key")
            return
        
        config = {
            "model_type": model_type,
            "base_url": base_url,
            "api_key": api_key,
            "model_name": model_name or "gpt-4"
        }
        
        try:
            config_file = settings.config_dir / "ai_config.json"
            with open(config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
            
            # 配置AI客户端
            ai_client.configure(base_url, api_key, model_name)
            
            logger.info("AI配置保存成功")
            messagebox.showinfo("成功", "配置保存成功！")
            self.window.destroy()
            
        except Exception as e:
            logger.error(f"保存AI配置失败: {e}")
            messagebox.showerror("错误", f"保存配置失败: {e}")