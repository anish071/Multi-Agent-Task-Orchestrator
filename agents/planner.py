from langchain.agents import Tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import HumanMessage
from config import Config
import json

class PlannerAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=Config.GEMINI_MODEL,
            google_api_key=Config.GOOGLE_API_KEY,
            temperature=Config.TEMPERATURE
        )
    
    def create_plan(self, user_input: str) -> dict:
        """Break down user input into a sequence of tasks"""
        
        prompt = f"""
        You are a task planning agent. Break down the following user request into a sequence of specific, actionable tasks.
        
        User Request: {user_input}
        
        Create a plan with the following structure:
        1. Identify what information needs to be retrieved
        2. Determine what needs to be summarized
        3. Specify what final output should be generated
        
        Return your response as a JSON object with this structure:
        {{
            "tasks": [
                {{
                    "step": 1,
                    "agent": "retriever",
                    "action": "specific action description",
                    "details": "detailed requirements"
                }},
                {{
                    "step": 2,
                    "agent": "summarizer", 
                    "action": "specific action description",
                    "details": "detailed requirements"
                }},
                {{
                    "step": 3,
                    "agent": "generator",
                    "action": "specific action description", 
                    "details": "detailed requirements"
                }}
            ],
            "overall_goal": "clear description of the end goal"
        }}
        """
        
        try:
            response = self.llm.invoke([HumanMessage(content=prompt)])
            
            # Extract JSON from response
            content = response.content
            if "```json" in content:
                json_str = content.split("```json")[1].split("```")[0].strip()
            else:
                json_str = content
            
            plan = json.loads(json_str)
            return {
                "success": True,
                "plan": plan,
                "message": f"Created plan with {len(plan['tasks'])} tasks"
            }
            
        except Exception as e:
            return {
                "success": False,
                "plan": None,
                "message": f"Planning failed: {str(e)}"
            }
    
    def get_tool(self):
        """Return LangChain tool for this agent"""
        return Tool(
            name="planner",
            description="Breaks down complex tasks into actionable steps",
            func=self.create_plan
        )