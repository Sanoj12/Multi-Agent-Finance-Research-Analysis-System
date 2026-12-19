# Multi-Agent-Finance-Research-and-Analysis-System
An AI-powered Multi-Agent Finance Research &amp; Analysis System design to collect,validate,store,and analyze Indian stock market data using multiple specialized agents.

The project aims to combine fundamental analysis,technical analysis,and financial news analysis to generate stock research reports.


🚀 Project Overview

The Multi-Agent Finance Research & Analysis System is a Python-based project that automates different stages of stock market research.

Instead of manually analyzing financial statements and stock price movements, the system uses specialized agents to perform individual research tasks.

The system focuses on Indian stock market companies and uses Yahoo Finance (yfinance) as its primary data source.

🎯 Project Objectives
 
 1. Automate financial data collection.
 2. Validate collected financial data before storage.
 3. Store structured financial information in PostgreSQL.
 4. Perform fundamental analysis(Income Statement,Balance Sheet,Cash FLow Statement)
 5. Perform technical analysis using historical stock data
 6. Integrate financial news analysis.
 7. Generate comprehensive stock research reports.


 ### Prerequisites

Install the following:

- Python (a version supported by the project dependencies)
- Git
- PostgreSQL
- Visual Studio Code (recommended)
- UV

Check that Python and Git are available:

```powershell
python --version
git --version
```

### 1. Install UV

```powershell
pip install uv
```

Check the installation:

```powershell
uv --version
```

### 2. Create the project directory

```powershell
mkdir Multi-Agent-Finance-Research-Analysis-System
cd Multi-Agent-Finance-Research-Analysis-System
```

### 3. Initialize the Backend project

```powershell
mkdir Backend
cd Backend
uv init
```

UV initializes a Python project and creates starter files such as `pyproject.toml` and `main.py`.

### 4. Create the virtual environment

```powershell
uv venv
```

To activate it in PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

You can also run commands with `uv run` without activating the environment manually.

### 5. Install project dependencies

```powershell
uv add pandas numpy yfinance sqlalchemy psycopg2-binary python-dotenv pydantic loguru
```

Install the testing dependency:

```powershell
uv add --dev pytest
```

`loguru` is optional if the project uses Python's built-in `logging` module.

Synchronize the environment from the project lock file:

```powershell
uv sync
```

### 6. Create the environment configuration

Create a `.env` file inside `Backend/`:

```env
DATABASE_URL=postgresql+psycopg2://YOUR_USERNAME:YOUR_PASSWORD@localhost:5432/finance_research_db
```

Replace the placeholders with your local PostgreSQL username and password. Do not commit real credentials.

Create or update `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
*.log
```

### 7. Create the PostgreSQL database

Open pgAdmin or the PostgreSQL terminal and execute:

```sql
CREATE DATABASE finance_research_db;
```

The database must exist before the application connects to it. Create tables through your SQLAlchemy model and table-creation or migration workflow.

### Prerequisites

Install the following:

- Python (a version supported by the project dependencies)
- Git
- PostgreSQL
- Visual Studio Code (recommended)
- UV

Check that Python and Git are available:

```powershell
python --version
git --version
```

### 1. Clone the GitHub repository

Open PowerShell or the VS Code terminal and run:

```powershell
git clone https://github.com/Sanoj12/Multi-Agent-Finance-Research-Analysis-System
```

Move into the cloned repository:

```powershell
cd Multi-Agent-Finance-Research-Analysis-System
```

### 2. Open the project in VS Code (optional)

```powershell
code .
```

### 3. Navigate to the Backend directory

```powershell
cd Backend
```

### 4. Install UV

If UV is not already installed:

```powershell
pip install uv
```

Check the installation:

```powershell
uv --version
```

### 5. Set up the Python environment

If the repository already contains `pyproject.toml` and `uv.lock`, do not run `uv init` again. Create/synchronize the environment from the existing project configuration:

```powershell
uv sync
```

If the project does not yet contain a `pyproject.toml` because you are setting it up for the first time, initialize it with:

```powershell
uv init
```

Then create the environment:

```powershell
uv venv
```

You can activate it in PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

You can also use `uv run` without manually activating the environment.

### 6. Install dependencies (only if they are not already declared)

Add the required packages to the project:

```powershell
uv add pandas numpy yfinance sqlalchemy psycopg2-binary python-dotenv pydantic loguru
uv add --dev pytest
```

If the dependencies are already listed in `pyproject.toml`, `uv sync` is normally all you need.

`loguru` is optional if the project uses Python's built-in `logging` module.

### 7. Configure environment variables

Create a `.env` file inside `Backend/`:

```env
DATABASE_URL=postgresql+psycopg2://YOUR_USERNAME:YOUR_PASSWORD@localhost:5432/finance_research_db
```

Replace the placeholders with your local PostgreSQL username and password. Never commit real credentials.

Make sure `.env` is listed in `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
*.log
```

If the repository does not already have a `.gitignore`, create one in the appropriate project directory.

### 8. Create the PostgreSQL database

Open pgAdmin or the PostgreSQL terminal and execute:

```sql
CREATE DATABASE finance_research_db;
```

The database must exist before the application connects to it. Create tables through your SQLAlchemy model and table-creation or migration workflow.


### 9. Run the project

From the `Backend/` directory:

```powershell
uv run python main.py
```





# Goal:
To explore and implement Agentic AI concepts by building a practical, real-world financial research and analysis system.


