import streamlit as st
import os
from orchestrator import TaskOrchestrator
from config import Config
import PyPDF2
import io

# Page configuration
st.set_page_config(
    page_title="Multi-Agent Task Orchestrator",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    st.title("🤖 Multi-Agent Task Orchestrator")
    st.markdown("*Powered by LangChain and Gemini 2.5 Pro*")
    
    # Check API key
    if not Config.GOOGLE_API_KEY:
        st.error("⚠️ Please set your GOOGLE_API_KEY in the .env file")
        st.info("1. Copy .env.example to .env\n2. Add your Gemini API key\n3. Restart the application")
        return
    
    # Initialize orchestrator
    if 'orchestrator' not in st.session_state:
        st.session_state.orchestrator = TaskOrchestrator()
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Output format selection
        output_format = st.selectbox(
            "Output Format",
            ["report", "article", "summary", "presentation"],
            index=0
        )
        
        st.header("📁 Optional Sources")
        
        # PDF upload
        uploaded_pdf = st.file_uploader(
            "Upload PDF Document",
            type=['pdf'],
            help="Upload a PDF to include in the analysis"
        )
        
        # URL input
        url_input = st.text_input(
            "Website URL",
            placeholder="https://example.com",
            help="Enter a URL to fetch content from"
        )
        
        # Agent flow visualization
        st.header("🔄 Agent Flow")
        if st.button("Show Agent Flow"):
            st.graphviz_chart(st.session_state.orchestrator.get_agent_flow_diagram())
    
    # Main interface
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("📝 Task Input")
        
        # Example tasks
        example_tasks = [
            "Write a comprehensive report on 2024 AI trends",
            "Analyze the impact of remote work on productivity",
            "Create a summary of renewable energy developments",
            "Generate a market analysis for electric vehicles"
        ]
        
        selected_example = st.selectbox(
            "Choose an example task (optional)",
            [""] + example_tasks
        )
        
        # Task input
        user_task = st.text_area(
            "Enter your task:",
            value=selected_example,
            height=100,
            placeholder="Describe what you want the AI agents to accomplish..."
        )
        
        # Execute button
        if st.button("🚀 Execute Task", type="primary", disabled=not user_task.strip()):
            # Prepare sources
            sources = []
            
            if uploaded_pdf:
                pdf_content = uploaded_pdf.read()
                sources.append({
                    'type': 'pdf',
                    'content': pdf_content
                })
            
            if url_input.strip():
                sources.append({
                    'type': 'url',
                    'url': url_input.strip()
                })
            
            # Execute the task
            with st.container():
                st.header("🔄 Execution Progress")
                
                result = st.session_state.orchestrator.execute_task(
                    user_task.strip(),
                    sources if sources else None,
                    output_format
                )
                
                if result["success"]:
                    # Display results
                    st.header("📊 Results")
                    
                    results = result["results"]
                    
                    # Plan
                    with st.expander("📋 Execution Plan", expanded=False):
                        if "plan" in results:
                            st.json(results["plan"])
                    
                    # Retrieved Data
                    with st.expander("🔍 Retrieved Information", expanded=False):
                        if "retrieved_data" in results:
                            for i, data in enumerate(results["retrieved_data"]):
                                st.subheader(f"Source {i+1}: {data['source']}")
                                st.text_area(
                                    f"Content {i+1}",
                                    data['content'][:1000] + "..." if len(data['content']) > 1000 else data['content'],
                                    height=200,
                                    key=f"retrieved_{i}"
                                )
                    
                    # Summary
                    with st.expander("📝 Summary", expanded=True):
                        if "summary" in results:
                            st.markdown(results["summary"])
                    
                    # Final Output
                    st.header("✨ Final Output")
                    if "final_output" in results:
                        st.markdown(results["final_output"])
                        
                        # Download option
                        st.download_button(
                            label="📥 Download Result",
                            data=results["final_output"],
                            file_name=f"ai_task_result.txt",
                            mime="text/plain"
                        )
                
                else:
                    st.error(f"❌ Task execution failed: {result.get('error', 'Unknown error')}")
    
    with col2:
        st.header("📋 Execution Log")
        
        if hasattr(st.session_state, 'orchestrator') and st.session_state.orchestrator.execution_log:
            for log_entry in st.session_state.orchestrator.execution_log:
                with st.container():
                    st.markdown(f"""
                    **{log_entry['status']} {log_entry['agent']}** _{log_entry['timestamp']}_  
                    {log_entry['message']}
                    """)
                    st.divider()
        else:
            st.info("Execution log will appear here during task processing...")
    
    # Footer
    st.markdown("---")
    st.markdown(
        "Built with ❤️ using [Streamlit](https://streamlit.io), "
        "[LangChain](https://langchain.com), and [Gemini 2.5 Pro](https://deepmind.google/technologies/gemini/)"
    )

if __name__ == "__main__":
    main()