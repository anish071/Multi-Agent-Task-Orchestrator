from langchain.agents import Tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import HumanMessage
from config import Config
import requests
import PyPDF2
import io

class RetrieverAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=Config.GEMINI_MODEL,
            google_api_key=Config.GOOGLE_API_KEY,
            temperature=Config.TEMPERATURE
        )
    
    def retrieve_information(self, query: str, sources: list = None) -> dict:
        """Retrieve information based on query and optional sources"""
        
        retrieved_data = []
        
        # If sources provided, process them
        if sources:
            for source in sources:
                if source.get('type') == 'pdf':
                    data = self._process_pdf(source.get('content'))
                    retrieved_data.append({
                        'source': 'PDF Document',
                        'content': data
                    })
                elif source.get('type') == 'url':
                    data = self._fetch_url_content(source.get('url'))
                    retrieved_data.append({
                        'source': source.get('url'),
                        'content': data
                    })
        
        # Generate mock research data if no sources provided
        if not retrieved_data:
            mock_data = self._generate_mock_research(query)
            retrieved_data.append({
                'source': 'Generated Research',
                'content': mock_data
            })
        
        return {
            "success": True,
            "data": retrieved_data,
            "message": f"Retrieved {len(retrieved_data)} sources of information"
        }
    
    def _process_pdf(self, pdf_content: bytes) -> str:
        """Extract text from PDF content"""
        try:
            pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_content))
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            return text[:5000]  # Limit to first 5000 chars
        except Exception as e:
            return f"Error processing PDF: {str(e)}"
    
    def _fetch_url_content(self, url: str) -> str:
        """Fetch content from URL (simplified)"""
        try:
            response = requests.get(url, timeout=10)
            return response.text[:5000]  # Limit to first 5000 chars
        except Exception as e:
            return f"Error fetching URL: {str(e)}"
    
    def _generate_mock_research(self, query: str) -> str:
        """Generate mock research data using LLM"""
        prompt = f"""
        Generate comprehensive research information about: {query}
        
        Provide detailed, factual information that would be useful for creating a report.
        Include key points, statistics, trends, and relevant details.
        Format the response as structured information with clear sections.
        """
        
        try:
            response = self.llm.invoke([HumanMessage(content=prompt)])
            return response.content
        except Exception as e:
            return f"Error generating research: {str(e)}"
    
    def get_tool(self):
        """Return LangChain tool for this agent"""
        return Tool(
            name="retriever",
            description="Retrieves information from various sources including PDFs, URLs, and generates research data",
            func=self.retrieve_information
        )