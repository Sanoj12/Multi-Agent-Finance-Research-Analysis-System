📊 Multi-Agent Finance Research & Analysis System

An AI-powered financial research that  automates company research and financial analysis for the indian stock market.

Built using LangGraph,FastAPI,Postgresql,and nextjs,the system uses specialized AI agents to retrieve financial data,perform analysis,and generate research reports


🚀 Live Demo


-Frontend : https://multi-agent-finance-research-analys.vercel.app/

-Backend API : https://multi-agent-finance-research-analysis-91mh.onrender.com




🛠️ Technology Stack

Backend: Python, FastAPI, LangGraph, LangChain, Groq, PostgreSQL, SQLAlchemy, yfinance, Pandas, Pydantic.

Frontend: Next.js, React, TypeScript, Recharts.

Deployment & Monitoring: Render, Vercel, LangSmith.




🔄 Workflow

1. User Input: Receive the company ticker and      financial research question.

2. Query Understanding: Identify the company ticker,company name,and required information using an ai agent.

3. Database check: Check PostgreSQL to determine whether the required financial data is available.

4. Data Retrieval: Retrieve existing financial information from PostgreSQL when available.

5. Data Collection: If required data is unavailable,collect information using yahoo finance(yfinance).

6. Data validation: Validate the collected information

7. Data Storage: Save the collected financial information in PostgreSQL.

8. Analysis: Perform funadmental and/or technical analysis using specialized agents.

9. Generate Report: Generate the final research report

10. Response: Return the research report through the fastAPI endpoint.

11. Dashboard Display: Present the results through the NextJS dashboard.




⚙️ Getting Started

Clone the repository:

git clone https://github.com/Sanoj12/Multi-Agent-Finance-Research-and-Analysis-System.git

cd Multi-Agent-Finance-Research-and-Analysis-System



**For complete installation and configuration instructions, refer to:**

[Backend Setup and Documentation](./Backend/README.md)

[Frontend Setup and Documentation](./Frontend/README.md)





🌐 Deployment

Component            Platform

Frontend             Vercel

Backend              Render

Database             PostgreSQL





🎯 Project Goal

To explore and implement Agentic AI concepts by building a practical financial research system using specialized AI agents, financial data processing, and modern web technologies.




👨‍💻 Author

Sanoj C Sam

GitHub: Sanoj12