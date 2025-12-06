from langchain.agents import Tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import HumanMessage
from config import Config

class SummarizerAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=Config.GEMINI_MODEL,
            google_api_key=Config.GOOGLE_API_KEY,
            temperature=Config.TEMPERATURE
        )
    
    def summarize_content(self, content_list: list, focus_area: str = None) -> dict:
        """Summarize retrieved content with optional focus area"""
        
        if not content_list:
            return {
                "success": False,
                "summary": None,
                "message": "No content provided for summarization"
            }
        
        # Combine all content
        combined_content = ""
        for item in content_list:
            source = item.get('source', 'Unknown')
            content = item.get('content', '')
            combined_content += f"\n--- Source: {source} ---\n{content}\n"
        
        # Create summarization prompt
        focus_instruction = f"Focus particularly on: {focus_area}" if focus_area else ""
        
        prompt = f"""
        Summarize the following content into key points and insights.
        {focus_instruction}
        
        Content to summarize:
        {combined_content}
        
        Provide a structured summary with:
        1. Key Points (bullet points)
        2. Important Statistics or Data
        3. Main Trends or Patterns
        4. Critical Insights
        
        Keep the summary comprehensive but concise.
        """
        
        try:
            response = self.llm.invoke([HumanMessage(content=prompt)])
            
            return {
                "success": True,
                "summary": response.content,
                "message": f"Successfully summarized {len(content_list)} sources"
            }
            
        except Exception as e:
            return {
                "success": False,
                "summary": None,
                "message": f"Summarization failed: {str(e)}"
            }
    
    def get_tool(self):
        """Return LangChain tool for this agent"""
        return Tool(
            name="summarizer",
            description="Summarizes long documents and search results into key insights",
            func=self.summarize_content
        )