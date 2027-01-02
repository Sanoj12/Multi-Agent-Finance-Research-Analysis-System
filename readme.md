# 📊 Multi-Agent Finance Research & Analysis System

An AI-powered financial research platform that automates company research and financial analysis for the Indian stock market.

Built using **LangGraph, FastAPI, PostgreSQL, and Next.js**, the system uses specialized AI agents to retrieve financial data, perform analysis, and generate research reports.

## 🚀 Live Demo

- **Frontend:** [FinSight AI](https://multi-agent-finance-research-analys.vercel.app/)
- **Backend API:** [FastAPI Backend](https://multi-agent-finance-research-analysis-91mh.onrender.com)
- **API Documentation:** [Swagger UI](https://multi-agent-finance-research-analysis-91mh.onrender.com/docs)

## 🛠️ Technology Stack

**Backend:** Python, FastAPI, LangGraph, LangChain, Groq, PostgreSQL, SQLAlchemy, yfinance, Pandas, Pydantic.

**Frontend:** Next.js, React, TypeScript, Recharts.

**Deployment & Monitoring:** Render, Vercel, LangSmith.

## 🔄 Workflow

1. **User Input:** Receive the company ticker and financial research question.
2. **Query Understanding:** Identify the company ticker, company name, and required information using an AI agent.
3. **Database Check:** Check PostgreSQL to determine whether the required financial data is available.
4. **Data Retrieval:** Retrieve existing financial information from PostgreSQL when available.
5. **Data Collection:** If required data is unavailable, collect financial information using Yahoo Finance (`yfinance`).
6. **Data Validation:** Validate the collected financial information.
7. **Data Storage:** Save the collected financial information in PostgreSQL.
8. **Analysis:** Perform fundamental and/or technical analysis using specialized agents.
9. **Report Generation:** Generate the final research report.
10. **API Response:** Return the research report through the FastAPI endpoint.
11. **Dashboard Display:** Present the results through the Next.js dashboard.

## ⚙️ Getting Started

### Clone the Repository

```bash
git clone https://github.com/Sanoj12/Multi-Agent-Finance-Research-and-Analysis-System.git

cd Multi-Agent-Finance-Research-and-Analysis-System
```

### Documentation

For complete installation and configuration instructions, refer to:

- [Backend Setup and Documentation](./Backend/README.md)
- [Frontend Setup and Documentation](./Frontend/README.md)

## 🌐 Deployment

| Component | Platform |
|---|---|
| Frontend | Vercel |
| Backend | Render |
| Database | PostgreSQL |

## 🎯 Project Goal

To explore and implement Agentic AI concepts by building a practical financial research system using specialized AI agents, financial data processing, and modern web technologies.

## 🚧 Project Status

**Under Active Development**

## 👨‍💻 Author

**Sanoj C Sam**

- GitHub: [Sanoj12](https://github.com/Sanoj12)

---

