import json
import os
# 假设使用 google-generativeai 或 openai，这里提供一个通用的调用封装逻辑
# import google.generativeai as genai

class ResumeOptimizationAgent:
    def __init__(self, api_key: str):
        """
        初始化 Agent，配置 API Key 和基础模型
        """
        self.api_key = api_key
        # 实际使用时在这里初始化客户端
        # genai.configure(api_key=self.api_key)
        # self.model = genai.GenerativeModel('gemini-1.5-pro')

    def _call_llm(self, prompt: str) -> str:
        """
        内部方法：调用大语言模型（此处为伪代码，请替换为你实际使用的 LLM SDK）
        """
        # ---------------------------------------------------------
        # 真实环境调用示例 (以 Gemini 为例):
        # response = self.model.generate_content(prompt)
        # return response.text
        # ---------------------------------------------------------
        
        # 为了演示，这里直接返回一段模拟的 JSON 字符串
        print("[System] 正在调用 LLM 进行深度分析...")
        return """
        {
            "match_score": 85,
            "core_matching_points": ["熟悉海洋生态学", "具备高通量测序分析经验"],
            "missing_skills": ["R语言数据可视化经验需更突出", "缺乏实地科考的统筹经验"],
            "optimization_suggestions": [
                {"section": "项目经验", "suggestion": "在描述中具体量化数据，例如说明处理了多少样本，测序数据量多大。"},
                {"section": "专业技能", "suggestion": "将生态位分化和食性分析的关键词前置，与JD要求的核心能力直接对齐。"}
            ],
            "mock_interview": [
                {"question": "请详细描述一下你之前是如何使用18S rRNA高通量测序进行分析的？", "intent": "考察专业技能的真实深度"},
                {"question": "在对比不同物种（如黑海参和玉足海参）的生态位时，你遇到了哪些困难？如何解决的？", "intent": "考察解决科研难题的能力及项目经历的真实性"},
                {"question": "JD中提到需要较强的数据分析能力，你能结合你的毕业论文谈谈你的数据处理流程吗？", "intent": "考察技能与岗位的直接匹配度"}
            ]
        }
        """

    def analyze_offer(self, resume_text: str, jd_text: str) -> dict:
        """
        核心方法：输入简历和JD，输出分析报告
        """
        prompt = f"""
        你现在是一位资深的资深技术HR和职业规划导师。你的任务是评估候选人简历与职位描述（JD）的匹配度，并提供优化建议。

        【职位描述 (JD)】:
        {jd_text}

        【候选人简历】:
        {resume_text}

        请根据以上信息进行深度分析，并**必须且仅**以严格的 JSON 格式输出结果，不要包含任何额外的解释文本或Markdown代码块标记。JSON 结构如下：
        {{
            "match_score": (整数，0-100的匹配度评分),
            "core_matching_points": [(字符串列表，列出3个最匹配的亮点)],
            "missing_skills": [(字符串列表，列出简历中缺失或薄弱的JD要求技能)],
            "optimization_suggestions": [
                {{"section": "模块名称（如：项目经验）", "suggestion": "具体的修改建议，如何改写能更贴合JD"}}
            ],
            "mock_interview": [
                {{"question": "基于简历和JD生成的面试题", "intent": "考察意图"}}
            ]
        }}
        """
        
        response_text = self._call_llm(prompt)
        
        # 清理可能存在的 Markdown 格式
        response_text = response_text.strip()
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]
            
        try:
            analysis_result = json.loads(response_text)
            return analysis_result
        except json.JSONDecodeError as e:
            print(f"解析 JSON 失败: {e}")
            return {}

    def print_report(self, result: dict):
        """
        将 JSON 结果格式化输出为终端报告
        """
        if not result:
            print("未能生成有效报告。")
            return

        print("\n" + "="*50)
        print("📊 [Agent 诊断报告] 简历 x JD 匹配分析")
        print("="*50)
        print(f"🎯 总体匹配度评分: {result.get('match_score', 0)} / 100")
        
        print("\n✨ 核心匹配亮点:")
        for point in result.get('core_matching_points', []):
            print(f"  ✓ {point}")
            
        print("\n⚠️ 缺失或待加强技能:")
        for skill in result.get('missing_skills', []):
            print(f"  - {skill}")
            
        print("\n📝 简历精修建议:")
        for rec in result.get('optimization_suggestions', []):
            print(f"  ➤ 【{rec['section']}】: {rec['suggestion']}")
            
        print("\n🎤 模拟面试题 (建议重点准备):")
        for i, mock in enumerate(result.get('mock_interview', []), 1):
            print(f"  Q{i}: {mock['question']}")
            print(f"      (💡 考察意图: {mock['intent']})")
        print("="*50 + "\n")


# ==========================================
# 测试运行
# ==========================================
if __name__ == "__main__":
    # 初始化 Agent
    agent = ResumeOptimizationAgent(api_key="your_api_key_here")

    # 准备测试数据
    sample_resume = """
    教育背景：本科应届生（2026年4月毕业）
    研究方向：海洋生物学与生态学
    项目经验：
    1. 热带海参生态共存机制研究：负责黑海参 (Holothuria atra) 和玉足海参 (Holothuria leucospilota) 在珊瑚礁生境中的对比研究。
    2. 毕业论文：聚焦海参的生态位分化和食性分析，熟练使用 18S rRNA 高通量测序技术进行肠道内容物及沉积物微生物群落分析。
    """

    sample_jd = """
    岗位：海洋生态数据分析研究员
    职责：
    1. 参与海洋底栖生物的生态学调查与数据分析工作。
    2. 负责处理高通量测序数据，评估物种多样性与生态位关系。
    3. 撰写科研报告及相关文献综述。
    要求：海洋生物学、生态学相关专业本科及以上学历；熟悉分子生物学技术及测序数据流；具备较强的逻辑思维和科研攻关能力。
    """

    # 执行分析
    report = agent.analyze_offer(sample_resume, sample_jd)
    
    # 打印报告
    agent.print_report(report)