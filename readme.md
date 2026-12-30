
## Frontend - Multi-Agent-Finance Research & Analysis System


The frontend is web-based research dashboard that allows users to interact with the multi-agent finance research and analysis system.

it enable users to submit company ticker and research queries and view financial analysis results through an interactive.


✨ Features

- Interactive financial research dashboard
- Natural-language stock research queries.
- Fundamental and technical analysis results
- Interactive charts using Recharts
- Backend  Api integration

🎯 Problem Solved

-Simplifies stock market research
- Reduce manual financial data analysis


🛠️ Technology Stack

Technology                 Purpose

Next.js                    Frontend framework

React & TypeScript         UI development

Recharts                   Interactive financial charts

REST API                   Backend communication

Vercel                     Deployment



🔗 Backend Integration

The frontend communicates with the FastAPI backend through REST API requests.

Backend URL:

https://multi-agent-finance-research-analysis.onrender.com

Analysis Endpoint:

POST /api/analyze

Example Request:

{
  "user_query": "Analyze the financial performance of apple"
  "ticker:"AAPL"
}

⚙️ Installation and Setup

1. Clone Repository

git clone https://github.com/Sanoj12/Multi-Agent-Finance-Research-and-Analysis-System.git

2. Navigate to Frontend

cd Multi-Agent-Finance-Research-and-Analysis-System/Frontend

3. Install Dependencies

npm install

4. Configure Environment Variables

Create .env.local:

NEXT_PUBLIC_API_URL=https://multi-agent-finance-research-analysis.onrender.com

5. Run Development Server

npm run dev

Open in browser:

http://localhost:3000

🌐 Deployment

The frontend is deployed using vercel

# Goal:
To explore and implement Agentic AI concepts by building a practical, real-world financial research and analysis system.


