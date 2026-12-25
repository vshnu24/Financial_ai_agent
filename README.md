# Financial AI Agent

A Streamlit financial assistant with live market quotes, a LangGraph agent, and
document retrieval over local financial reports.

## Setup

The project requires Python 3.13 or later.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e .
```

Create a `.env` file in the project root:

```text
GROQ_API_KEY=your_groq_api_key
FINNHUB_API_KEY=your_finnhub_api_key
# Optional:
# GROQ_MODEL=openai/gpt-oss-20b
```

## Run

Streamlit app:

```powershell
.venv\Scripts\python.exe -m streamlit run app.py
```

Command-line app:

```powershell
.venv\Scripts\python.exe main.py
```