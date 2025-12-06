# Multi-Agent Task Orchestrator

A full-stack AI application where multiple intelligent agents work together to solve complex tasks using LangChain and Gemini 2.5 Pro.

## Features

- **Multi-Agent Architecture**: Four specialized agents working in pipeline
  - 🧠 **Planner Agent**: Breaks down complex tasks into actionable steps
  - 🔍 **Retriever Agent**: Gathers information from various sources
  - 📝 **Summarizer Agent**: Processes and summarizes information
  - ✨ **Generator Agent**: Creates final output in multiple formats

- **Interactive Web Interface**: Built with Streamlit
  - Real-time progress tracking
  - Visual agent flow diagram
  - Expandable result cards
  - Execution logs sidebar

- **Flexible Input Sources**:
  - PDF document upload
  - URL content fetching
  - AI-generated research data

- **Multiple Output Formats**:
  - Professional reports
  - Articles
  - Summaries
  - Presentation formats

## Setup

1. **Clone and install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API key**:
   ```bash
   cp .env.example .env
   # Edit .env and add your Google API key
   ```

3. **Get Gemini API Key**:
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key
   - Add it to your `.env` file

4. **Run the application**:
   ```bash
   streamlit run streamlit_app.py
   ```

## Usage

1. Enter a high-level task (e.g., "Write a report on 2024 AI trends")
2. Optionally upload PDFs or provide URLs for additional context
3. Select your preferred output format
4. Click "Execute Task" and watch the agents work together
5. View results in expandable sections and download the final output

## Example Tasks

- "Write a comprehensive report on 2024 AI trends"
- "Analyze the impact of remote work on productivity"
- "Create a summary of renewable energy developments"
- "Generate a market analysis for electric vehicles"

## Architecture

```
User Input → Planner → Retriever → Summarizer → Generator → Final Output
```

Each agent is implemented as a modular component with LangChain integration, allowing for easy extension and customization.

## Technologies Used

- **LangChain**: Agent framework and tool management
- **Google Gemini 2.5 Pro**: Core language model
- **Streamlit**: Web interface
- **Python**: Backend implementation

## License

MIT License