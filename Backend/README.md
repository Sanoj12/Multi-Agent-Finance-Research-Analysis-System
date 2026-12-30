Backend-Multi-Agent Finance Research & Analysis System


🚀 Overview

It is developed using Python and FastAPI.it coordinates specialized agents to collect,validate,store and analyze indian stock market financial data.

The system combines fundamental and technical analysis to generate structured financial research reports.

✨ Features

- REST API development using FastAPI.
- Multi-agent architecture.
- Agent orchestration using LangGraph.
- financial data collection using Yahoo Finance      (yfinance)
- Postgresql database integration
- Fundamental financial analysis.
- Technical analysis using historical stock data.
- AI-powered financial research reports


🎯 Problem Solved

- Reduces manual financial data collection.
- Separates research tasks using specialized agents.
- Simplifies stock market research through automated analysis.


🛠️ Technology Stack

Technology                       Purpose

Python                           Backend programming

FastAPI                          REST API development

LangGraph                        Agent workflow orchestration

yfinance                         Financial data collection

PostgreSQL                       Financial data storage

SQLAlchemy                       Database interaction

Render                           Backend deployment


🔄 Multi-Agent Workflow

1. Receive the user's financial research query
2. Identify the company ticker,company name and required financial data using an AI Agent.
3. Check PostgreSQL to se whether the required data is available
4. If data exists in database,fetch it from the database.
5. If data is not available,collect if from yahoo finance api using yfinance.
6. Validate the collected financial data and save it to database.
7. Perform fundamental and technique analysis using agents.
8. Generate the final research report and return it through the fastapi endpoint


The backend exposes REST API endpoints using FastAPI.

Live Backend:

https://multi-agent-finance-research-analysis.onrender.com


Database Integration

PostgreSQL is used for structured financial data storage.

Database operations are managed using SQLAlchemy.

Database Configuration

Create a .env file:

DATABASE_URL=your_postgresql_database_url


## ⚙️ Installation and Setup

### 1. Clone Repository

```bash
git clone https://github.com/Sanoj12/Multi-Agent-Finance-Research-and-Analysis-System.git
```

### 2. Navigate to Backend

```bash
cd Multi-Agent-Finance-Research-and-Analysis-System/Backend
```

### 3. Install uv

If uv is not already installed:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify installation:

```bash
uv --version
```

### 4. Install Project Dependencies

If your project contains `pyproject.toml` and `uv.lock`:

```bash
uv sync
```

If your project uses `requirements.txt`:

```bash
uv venv
uv pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file:

```env
DATABASE_URL=postgresql_database_url
GROQ_API_KEY=groq_api_key
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=langsmith_api_key
LANGSMITH_PROJECT=multi-agent-finance-research
LANGSMITH_ENDPOINT=
```

Add other required API credentials based on your application configuration.

### 6. Run Backend Server

```bash
uv run uvicorn main:app --reload
```

If using a requirements.txt-based setup with a virtual environment:

```bash
uv run --active uvicorn main:app --reload
```

### 7. Open API Documentation

```text
http://localhost:8000/docs
```


🎯 Project Goal
To explore and implement Agentic AI concepts by building a practical, real-world financial research and analysis system.


👨‍💻 Project Status
Under active development.