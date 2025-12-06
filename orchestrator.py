from agents.planner import PlannerAgent
from agents.retriever import RetrieverAgent
from agents.summarizer import SummarizerAgent
from agents.generator import GeneratorAgent
import streamlit as st
import time

class TaskOrchestrator:
    def __init__(self):
        self.planner = PlannerAgent()
        self.retriever = RetrieverAgent()
        self.summarizer = SummarizerAgent()
        self.generator = GeneratorAgent()
        
        self.execution_log = []
    
    def execute_task(self, user_input: str, sources: list = None, output_format: str = "report"):
        """Execute the complete multi-agent pipeline"""
        
        self.execution_log = []
        results = {}
        
        # Step 1: Planning
        st.write("🧠 **Planning Agent**: Analyzing your request...")
        progress_bar = st.progress(0)
        
        plan_result = self.planner.create_plan(user_input)
        self._log_step("Planner", plan_result["message"], plan_result["success"])
        
        if not plan_result["success"]:
            return {"success": False, "error": "Planning failed", "log": self.execution_log}
        
        results["plan"] = plan_result["plan"]
        progress_bar.progress(25)
        
        # Step 2: Information Retrieval
        st.write("🔍 **Retriever Agent**: Gathering information...")
        
        # Extract retrieval requirements from plan
        retrieval_query = user_input
        for task in plan_result["plan"]["tasks"]:
            if task["agent"] == "retriever":
                retrieval_query = task["details"]
                break
        
        retrieval_result = self.retriever.retrieve_information(retrieval_query, sources)
        self._log_step("Retriever", retrieval_result["message"], retrieval_result["success"])
        
        if not retrieval_result["success"]:
            return {"success": False, "error": "Information retrieval failed", "log": self.execution_log}
        
        results["retrieved_data"] = retrieval_result["data"]
        progress_bar.progress(50)
        
        # Step 3: Summarization
        st.write("📝 **Summarizer Agent**: Processing information...")
        
        # Extract focus area from plan
        focus_area = None
        for task in plan_result["plan"]["tasks"]:
            if task["agent"] == "summarizer":
                focus_area = task["details"]
                break
        
        summary_result = self.summarizer.summarize_content(
            retrieval_result["data"], 
            focus_area
        )
        self._log_step("Summarizer", summary_result["message"], summary_result["success"])
        
        if not summary_result["success"]:
            return {"success": False, "error": "Summarization failed", "log": self.execution_log}
        
        results["summary"] = summary_result["summary"]
        progress_bar.progress(75)
        
        # Step 4: Final Generation
        st.write("✨ **Generator Agent**: Creating final output...")
        
        generation_result = self.generator.generate_final_output(
            summary_result["summary"],
            user_input,
            output_format
        )
        self._log_step("Generator", generation_result["message"], generation_result["success"])
        
        if not generation_result["success"]:
            return {"success": False, "error": "Final generation failed", "log": self.execution_log}
        
        results["final_output"] = generation_result["output"]
        progress_bar.progress(100)
        
        st.success("✅ Task completed successfully!")
        
        return {
            "success": True,
            "results": results,
            "log": self.execution_log
        }
    
    def _log_step(self, agent: str, message: str, success: bool):
        """Log execution step"""
        timestamp = time.strftime("%H:%M:%S")
        status = "✅" if success else "❌"
        
        log_entry = {
            "timestamp": timestamp,
            "agent": agent,
            "message": message,
            "success": success,
            "status": status
        }
        
        self.execution_log.append(log_entry)
    
    def get_agent_flow_diagram(self):
        """Generate a simple flow diagram for visualization"""
        return """
        digraph {
            rankdir=LR;
            node [shape=box, style=rounded];
            
            User [label="User Input"];
            Planner [label="Planner\\nAgent", color=blue];
            Retriever [label="Retriever\\nAgent", color=green];
            Summarizer [label="Summarizer\\nAgent", color=orange];
            Generator [label="Generator\\nAgent", color=red];
            Output [label="Final Output"];
            
            User -> Planner;
            Planner -> Retriever;
            Retriever -> Summarizer;
            Summarizer -> Generator;
            Generator -> Output;
        }
        """