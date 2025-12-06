from langchain.agents import Tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import HumanMessage
from config import Config

class GeneratorAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=Config.GEMINI_MODEL,
            google_api_key=Config.GOOGLE_API_KEY,
            temperature=Config.TEMPERATURE
        )
    
    def generate_final_output(self, summary: str, original_request: str, output_format: str = "report") -> dict:
        """Generate final output based on summary and original request"""
        
        if not summary:
            return {
                "success": False,
                "output": None,
                "message": "No summary provided for generation"
            }
        
        # Create generation prompt based on output format
        format_instructions = self._get_format_instructions(output_format)
        
        prompt = f"""
        Based on the following summary and original user request, generate a comprehensive final output.
        
        Original Request: {original_request}
        
        Summary of Research:
        {summary}
        
        Output Format: {output_format}
        {format_instructions}
        
        Generate a well-structured, professional output that fully addresses the original request.
        Use the research summary as the foundation but expand with logical reasoning and clear organization.
        """
        
        try:
            response = self.llm.invoke([HumanMessage(content=prompt)])
            
            return {
                "success": True,
                "output": response.content,
                "message": f"Successfully generated {output_format}"
            }
            
        except Exception as e:
            return {
                "success": False,
                "output": None,
                "message": f"Generation failed: {str(e)}"
            }
    
    def _get_format_instructions(self, output_format: str) -> str:
        """Get specific formatting instructions based on output type"""
        
        format_map = {
            "report": """
            Structure as a professional report with:
            - Executive Summary
            - Main Findings
            - Detailed Analysis
            - Conclusions and Recommendations
            """,
            "article": """
            Structure as an engaging article with:
            - Compelling headline
            - Introduction hook
            - Main body with subheadings
            - Conclusion
            """,
            "summary": """
            Structure as a concise summary with:
            - Key takeaways
            - Important details
            - Action items (if applicable)
            """,
            "presentation": """
            Structure as presentation points with:
            - Clear slide-like sections
            - Bullet points for key information
            - Visual descriptions where helpful
            """
        }
        
        return format_map.get(output_format, format_map["report"])
    
    def get_tool(self):
        """Return LangChain tool for this agent"""
        return Tool(
            name="generator",
            description="Generates final output in various formats based on summarized information",
            func=self.generate_final_output
        )