# AI自动学习助手

基于Browser Use的智能自动学习软件，支持Windows和macOS系统，能够自动识别和完成各种在线学习内容。

## 功能特性

### 🎯 核心功能
- **智能页面识别**: 自动识别课程页面类型（视频、文档、考试、课程列表）
- **自动学习控制**: 支持开始、暂停、继续、完成学习的完整流程控制
- **多内容类型支持**:
  - 视频类：自动播放至结束，实时显示播放进度
  - 文档类：智能滚动阅读，模拟人工阅读行为
  - 考试类：AI智能答题，支持单选、多选、判断题
  - 课程列表：批量完成未学课程

### 🖥️ 用户界面
- **双区域布局**: 左侧内嵌浏览器，右侧功能控制区
- **现代化UI**: 基于CustomTkinter的美观界面
- **实时状态显示**: 学习进度、状态信息实时更新
- **操作日志**: 详细的操作记录和错误信息

### 🤖 AI集成
- **多模型支持**: 兼容OpenAI、Claude、Gemini等主流AI模型
- **智能分析**: 自动分析页面内容和学习要求
- **智能答题**: 基于AI的考试自动答题功能

### 📚 批量学习
- **批量配置**: 支持配置多个课程链接
- **自动排队**: 按顺序自动完成所有课程
- **进度跟踪**: 实时显示批量学习进度

## 安装指南

### 1. 克隆项目
```bash
git clone <repository-url>
cd mimi-learning
```

### 2. 安装依赖

**标准安装：**
```bash
python3 install.py
```

**macOS用户（如遇到外部管理环境错误）：**
```bash
python3 setup_macos.py
```

**手动安装（虚拟环境）：**
```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# 或 venv\Scripts\activate  # Windows
pip install -r requirements.txt
playwright install chromium
```

### 4. 配置AI模型
首次运行时，点击"AI配置"按钮配置您的AI模型参数。

## 使用说明

### 基本使用流程
1. 启动程序: `python main.py`
2. 配置AI模型
3. 输入课程链接并开始学习

### 批量学习
支持配置多个课程链接进行批量自动学习。

## 技术架构

- **GUI框架**: CustomTkinter
- **浏览器自动化**: Playwright + Browser Use
- **AI集成**: OpenAI兼容API
- **日志系统**: Loguru

## 许可证

MIT License