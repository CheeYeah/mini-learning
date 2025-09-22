"""
AI客户端模块 - 处理与大模型的交互
"""
import asyncio
from typing import Optional, Dict, Any, List
from openai import AsyncOpenAI
from loguru import logger
from config.settings import settings

class AIClient:
    """AI客户端类"""
    
    def __init__(self):
        self.client: Optional[AsyncOpenAI] = None
        self.model_name = settings.model_name
        self.max_tokens = settings.max_tokens
        self.temperature = settings.temperature
        
    def configure(self, base_url: str, api_key: str, model_name: str = None):
        """配置AI客户端"""
        try:
            self.client = AsyncOpenAI(
                base_url=base_url,
                api_key=api_key
            )
            if model_name:
                self.model_name = model_name
            logger.info(f"AI客户端配置成功: {base_url}")
            return True
        except Exception as e:
            logger.error(f"AI客户端配置失败: {e}")
            return False
    
    async def analyze_page_content(self, page_html: str, page_url: str) -> Dict[str, Any]:
        """分析页面内容，识别页面类型和学习内容"""
        if not self.client:
            raise ValueError("AI客户端未配置")
        
        prompt = f"""
        请分析以下网页内容，识别页面类型和学习内容：
        
        页面URL: {page_url}
        页面HTML内容: {page_html[:5000]}...
        
        请返回JSON格式的分析结果，包含：
        1. page_type: "course_list" | "video" | "document" | "exam" | "unknown"
        2. content_info: 具体内容信息
        3. learning_actions: 建议的学习操作
        4. completion_indicators: 完成状态的判断标准
        
        示例返回格式：
        {{
            "page_type": "video",
            "content_info": {{
                "title": "课程标题",
                "duration": "视频时长",
                "video_element": "视频元素选择器"
            }},
            "learning_actions": ["play_video", "wait_completion"],
            "completion_indicators": ["video_ended", "progress_100%"]
        }}
        """
        
        try:
            response = await self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": "你是一个专业的网页内容分析助手，擅长识别在线学习平台的页面类型和内容。"},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=self.max_tokens,
                temperature=self.temperature
            )
            
            result = response.choices[0].message.content
            logger.info(f"页面分析完成: {page_url}")
            return {"success": True, "analysis": result}
            
        except Exception as e:
            logger.error(f"页面分析失败: {e}")
            return {"success": False, "error": str(e)}
    
    async def generate_exam_answers(self, questions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """生成考试答案"""
        if not self.client:
            raise ValueError("AI客户端未配置")
        
        prompt = f"""
        请为以下考试题目提供答案：
        
        题目列表: {questions}
        
        请返回JSON格式的答案，包含：
        1. question_id: 题目ID
        2. question_type: "single_choice" | "multiple_choice" | "true_false"
        3. answer: 答案（单选为选项字母，多选为选项字母列表，判断为true/false）
        4. confidence: 置信度（0-1）
        
        请基于常识和逻辑推理提供最合理的答案。
        """
        
        try:
            response = await self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": "你是一个专业的考试助手，能够分析题目并提供合理的答案。"},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=self.max_tokens,
                temperature=0.3  # 降低温度以获得更一致的答案
            )
            
            result = response.choices[0].message.content
            logger.info(f"考试答案生成完成，共{len(questions)}道题")
            return {"success": True, "answers": result}
            
        except Exception as e:
            logger.error(f"考试答案生成失败: {e}")
            return {"success": False, "error": str(e)}

# 全局AI客户端实例
ai_client = AIClient()