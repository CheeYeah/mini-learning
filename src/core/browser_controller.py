"""
浏览器控制器 - 基于Browser Use的自动化学习控制
"""
import asyncio
from typing import Optional, Dict, Any, List, Callable
from playwright.async_api import async_playwright, Browser, Page, BrowserContext
# from browser_use import Agent  # 暂时禁用，直接使用Playwright
from loguru import logger
from config.settings import settings
from src.ai.client import ai_client

class BrowserController:
    """浏览器控制器类"""
    
    def __init__(self):
        self.playwright = None
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None
        self.agent: Optional[Agent] = None
        self.is_learning = False
        self.is_paused = False
        
        # 回调函数
        self.on_status_change: Optional[Callable] = None
        self.on_progress_update: Optional[Callable] = None
        
    async def initialize(self):
        """初始化浏览器"""
        try:
            self.playwright = await async_playwright().start()
            self.browser = await self.playwright.chromium.launch(
                headless=settings.headless,
                args=['--no-sandbox', '--disable-dev-shm-usage']
            )
            self.context = await self.browser.new_context(
                viewport={'width': settings.browser_width, 'height': settings.browser_height}
            )
            self.page = await self.context.new_page()
            
            # 初始化Browser Use Agent (暂时禁用)
            # if ai_client.client:
            #     self.agent = Agent(
            #         task="自动学习助手",
            #         llm=ai_client.client,
            #         browser=self.browser
            #     )
            self.agent = None  # 暂时设为None，直接使用Playwright
            
            logger.info("浏览器初始化成功")
            return True
            
        except Exception as e:
            logger.error(f"浏览器初始化失败: {e}")
            return False
    
    async def navigate_to_url(self, url: str) -> bool:
        """导航到指定URL"""
        try:
            if not self.page:
                await self.initialize()
            
            await self.page.goto(url, timeout=settings.page_load_timeout * 1000)
            await self.page.wait_for_load_state('networkidle')
            
            logger.info(f"成功导航到: {url}")
            return True
            
        except Exception as e:
            logger.error(f"导航失败: {e}")
            return False
    
    async def analyze_current_page(self) -> Dict[str, Any]:
        """分析当前页面"""
        try:
            if not self.page:
                return {"success": False, "error": "浏览器未初始化"}
            
            # 获取页面信息
            url = self.page.url
            title = await self.page.title()
            html_content = await self.page.content()
            
            # 使用AI分析页面
            analysis = await ai_client.analyze_page_content(html_content, url)
            
            return {
                "success": True,
                "url": url,
                "title": title,
                "analysis": analysis
            }
            
        except Exception as e:
            logger.error(f"页面分析失败: {e}")
            return {"success": False, "error": str(e)}
    
    async def start_learning(self) -> bool:
        """开始学习"""
        try:
            if self.is_learning:
                logger.warning("学习已在进行中")
                return False
            
            self.is_learning = True
            self.is_paused = False
            
            if self.on_status_change:
                self.on_status_change("learning", "开始学习...")
            
            # 分析当前页面
            page_info = await self.analyze_current_page()
            if not page_info["success"]:
                self.is_learning = False
                return False
            
            # 根据页面类型执行相应的学习策略
            await self._execute_learning_strategy(page_info)
            
            return True
            
        except Exception as e:
            logger.error(f"开始学习失败: {e}")
            self.is_learning = False
            return False
    
    async def pause_learning(self):
        """暂停学习"""
        self.is_paused = True
        if self.on_status_change:
            self.on_status_change("paused", "学习已暂停")
        logger.info("学习已暂停")
    
    async def resume_learning(self):
        """继续学习"""
        if not self.is_learning:
            return await self.start_learning()
        
        self.is_paused = False
        if self.on_status_change:
            self.on_status_change("learning", "继续学习...")
        logger.info("继续学习")
    
    async def stop_learning(self):
        """停止学习"""
        self.is_learning = False
        self.is_paused = False
        if self.on_status_change:
            self.on_status_change("stopped", "学习已停止")
        logger.info("学习已停止")
    
    async def _execute_learning_strategy(self, page_info: Dict[str, Any]):
        """执行学习策略"""
        try:
            analysis = page_info.get("analysis", {})
            if not analysis.get("success"):
                logger.error("页面分析失败，无法执行学习策略")
                return
            
            # 这里需要解析AI返回的分析结果
            # 由于AI返回的是文本，需要进一步处理
            page_type = self._extract_page_type(analysis.get("analysis", ""))
            
            if page_type == "video":
                await self._handle_video_learning()
            elif page_type == "document":
                await self._handle_document_learning()
            elif page_type == "exam":
                await self._handle_exam_learning()
            elif page_type == "course_list":
                await self._handle_course_list_learning()
            else:
                logger.warning(f"未知页面类型: {page_type}")
                
        except Exception as e:
            logger.error(f"执行学习策略失败: {e}")
    
    def _extract_page_type(self, analysis_text: str) -> str:
        """从AI分析结果中提取页面类型"""
        # 简单的关键词匹配，实际应该解析JSON
        if "video" in analysis_text.lower():
            return "video"
        elif "exam" in analysis_text.lower() or "quiz" in analysis_text.lower():
            return "exam"
        elif "document" in analysis_text.lower() or "text" in analysis_text.lower():
            return "document"
        elif "course_list" in analysis_text.lower() or "list" in analysis_text.lower():
            return "course_list"
        else:
            return "unknown"
    
    async def _handle_video_learning(self):
        """处理视频学习"""
        try:
            if self.on_progress_update:
                self.on_progress_update("正在播放视频...")
            
            # 查找视频元素并播放
            video_selector = "video"
            video_element = await self.page.query_selector(video_selector)
            
            if video_element:
                # 播放视频
                await video_element.click()
                logger.info("视频开始播放")
                
                # 监控视频播放进度
                while self.is_learning and not self.is_paused:
                    try:
                        # 检查视频是否结束
                        is_ended = await self.page.evaluate("""
                            () => {
                                const video = document.querySelector('video');
                                return video ? video.ended : false;
                            }
                        """)
                        
                        if is_ended:
                            logger.info("视频播放完成")
                            break
                        
                        # 获取播放进度
                        progress = await self.page.evaluate("""
                            () => {
                                const video = document.querySelector('video');
                                if (video && video.duration) {
                                    return Math.round((video.currentTime / video.duration) * 100);
                                }
                                return 0;
                            }
                        """)
                        
                        if self.on_progress_update:
                            self.on_progress_update(f"视频播放进度: {progress}%")
                        
                        await asyncio.sleep(settings.video_check_interval)
                        
                    except Exception as e:
                        logger.error(f"视频进度检查失败: {e}")
                        break
            else:
                logger.warning("未找到视频元素")
                
        except Exception as e:
            logger.error(f"视频学习处理失败: {e}")
    
    async def _handle_document_learning(self):
        """处理文档学习"""
        try:
            if self.on_progress_update:
                self.on_progress_update("正在阅读文档...")
            
            # 获取页面高度
            page_height = await self.page.evaluate("document.body.scrollHeight")
            viewport_height = await self.page.evaluate("window.innerHeight")
            
            scroll_position = 0
            scroll_step = viewport_height // 2
            
            while scroll_position < page_height and self.is_learning and not self.is_paused:
                # 滚动页面
                await self.page.evaluate(f"window.scrollTo(0, {scroll_position})")
                
                # 计算进度
                progress = min(100, int((scroll_position / page_height) * 100))
                if self.on_progress_update:
                    self.on_progress_update(f"文档阅读进度: {progress}%")
                
                scroll_position += scroll_step
                await asyncio.sleep(settings.auto_scroll_delay)
            
            logger.info("文档阅读完成")
            
        except Exception as e:
            logger.error(f"文档学习处理失败: {e}")
    
    async def _handle_exam_learning(self):
        """处理考试学习"""
        try:
            if self.on_progress_update:
                self.on_progress_update("正在分析考试题目...")
            
            # 提取题目信息
            questions = await self._extract_questions()
            
            if questions:
                # 使用AI生成答案
                answers_result = await ai_client.generate_exam_answers(questions)
                
                if answers_result.get("success"):
                    # 自动填写答案
                    await self._fill_exam_answers(answers_result.get("answers", []))
                    logger.info("考试答题完成")
                else:
                    logger.error("答案生成失败")
            else:
                logger.warning("未找到考试题目")
                
        except Exception as e:
            logger.error(f"考试学习处理失败: {e}")
    
    async def _handle_course_list_learning(self):
        """处理课程列表学习"""
        try:
            if self.on_progress_update:
                self.on_progress_update("正在处理课程列表...")
            
            # 查找未完成的课程链接
            course_links = await self.page.query_selector_all("a[href*='course'], a[href*='lesson']")
            
            for i, link in enumerate(course_links):
                if not self.is_learning or self.is_paused:
                    break
                
                try:
                    # 点击课程链接
                    await link.click()
                    await self.page.wait_for_load_state('networkidle')
                    
                    # 递归处理课程页面
                    page_info = await self.analyze_current_page()
                    await self._execute_learning_strategy(page_info)
                    
                    # 返回课程列表
                    await self.page.go_back()
                    await self.page.wait_for_load_state('networkidle')
                    
                    progress = int(((i + 1) / len(course_links)) * 100)
                    if self.on_progress_update:
                        self.on_progress_update(f"课程列表进度: {progress}%")
                        
                except Exception as e:
                    logger.error(f"处理课程 {i+1} 失败: {e}")
                    continue
            
            logger.info("课程列表处理完成")
            
        except Exception as e:
            logger.error(f"课程列表学习处理失败: {e}")
    
    async def _extract_questions(self) -> List[Dict[str, Any]]:
        """提取考试题目"""
        try:
            # 这里需要根据具体的考试页面结构来提取题目
            # 这是一个简化的实现
            questions = await self.page.evaluate("""
                () => {
                    const questions = [];
                    const questionElements = document.querySelectorAll('.question, .quiz-question, [class*="question"]');
                    
                    questionElements.forEach((element, index) => {
                        const questionText = element.querySelector('.question-text, .question-title, h3, h4')?.textContent?.trim();
                        const options = Array.from(element.querySelectorAll('.option, .choice, input[type="radio"], input[type="checkbox"]'))
                            .map(opt => opt.textContent?.trim() || opt.value);
                        
                        if (questionText) {
                            questions.push({
                                id: index + 1,
                                text: questionText,
                                options: options,
                                type: element.querySelector('input[type="checkbox"]') ? 'multiple_choice' : 
                                      element.querySelector('input[type="radio"]') ? 'single_choice' : 'true_false'
                            });
                        }
                    });
                    
                    return questions;
                }
            """)
            
            return questions
            
        except Exception as e:
            logger.error(f"题目提取失败: {e}")
            return []
    
    async def _fill_exam_answers(self, answers: List[Dict[str, Any]]):
        """填写考试答案"""
        try:
            # 这里需要根据具体的考试页面结构来填写答案
            # 这是一个简化的实现
            for answer in answers:
                question_id = answer.get("question_id", 0)
                answer_value = answer.get("answer")
                
                if answer_value:
                    # 根据题目类型填写答案
                    await self.page.evaluate(f"""
                        (questionId, answerValue) => {{
                            const questionElement = document.querySelectorAll('.question, .quiz-question')[questionId - 1];
                            if (questionElement) {{
                                const inputs = questionElement.querySelectorAll('input[type="radio"], input[type="checkbox"]');
                                inputs.forEach(input => {{
                                    if (input.value === answerValue || input.nextElementSibling?.textContent?.includes(answerValue)) {{
                                        input.click();
                                    }}
                                }});
                            }}
                        }}
                    """, question_id, answer_value)
            
            # 提交答案
            submit_button = await self.page.query_selector('button[type="submit"], .submit-btn, .submit')
            if submit_button:
                await submit_button.click()
                logger.info("考试答案已提交")
                
        except Exception as e:
            logger.error(f"答案填写失败: {e}")
    
    async def close(self):
        """关闭浏览器"""
        try:
            if self.browser:
                await self.browser.close()
            if self.playwright:
                await self.playwright.stop()
            logger.info("浏览器已关闭")
        except Exception as e:
            logger.error(f"关闭浏览器失败: {e}")

# 全局浏览器控制器实例
browser_controller = BrowserController()