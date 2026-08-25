🤖 Multi-Agent AI Research System

An AI-powered research assistant built with LangChain, Google Gemini, Tavily, and Streamlit.

📌 Overview

A multi-agent research system that automates web research through four stages:

Search → Read → Write → Critique

🔍 Search Agent — finds recent and relevant web sources using Tavily.

📖 Reader Agent — selects and extracts content from relevant URLs.

✍️ Writer Chain — generates a structured research report with Gemini.

🧐 Critic Chain — evaluates the report and provides a score and feedback.

🌐 Streamlit UI — provides an interactive interface for running the workflow.

🏗️ Architecture

User
 │
 ▼
Research Topic
 │
 ▼
Search Agent ──► Tavily
 │
 ▼
Reader Agent ──► Web Scraping
 │
 ▼
Writer Chain ──► Google Gemini
 │
 ▼
Critic Chain ──► Google Gemini
 │
 ▼
Final Research Report
 │
 ▼
Streamlit UI

🛠️ Tech Stack

Python

LangChain

Google Gemini

Tavily

Streamlit

Requests

BeautifulSoup

Trafilatura

Readability

Git & GitHub

📁 Project Structure

multi-agent-research-system/
├── src/
│   ├── agents/
│   │   └── agents.py
│   ├── pipelines/
│   │   └── pipeline.py
│   └── tools/
│       └── tools.py
├── app.py
├── main.py
├── demo.excalidraw
├── requirements.txt
├── .gitignore
└── README.md

🚀 Setup

1. Clone the repository

git clone https://github.com/Nagasai33/multi-agent-research-system.git
cd multi-agent-research-system

2. Create and activate a virtual environment

Windows PowerShell:

python -m venv .venv
.venv\Scripts\Activate.ps1

3. Install dependencies

pip install -r requirements.txt

4. Configure API keys

Create a .env file in the project root:

GOOGLE_API_KEY=your_google_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key

⚠️ Never commit .env or expose your API keys publicly.

▶️ Run

Streamlit Web App

python -m streamlit run app.py

Then open:

http://localhost:8501

Command Line

python main.py

💡 Example

Try a research topic such as:

Find recent remote Agentic AI jobs outside India for freshers.

The system searches for relevant sources, reads selected content, generates a report, and critiques the result.

🔮 Future Improvements

Parallel research agents

Better source validation

Improved report citation handling

Job-search specific agents

Persistent research history

Deployment to a cloud platform

👤 Author

Naga Sai

Built as a hands-on multi-agent AI project using LangChain and Google Gemini.