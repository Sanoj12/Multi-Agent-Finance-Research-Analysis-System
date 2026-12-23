from dotenv import load_dotenv
import os
from src.graph.workflow import graph

load_dotenv()


def run_graph():

    print("Tracing:", os.getenv("LANGSMITH_TRACING"))
    print("Project:", os.getenv("LANGSMITH_PROJECT"))
    print("API key loaded:", bool(os.getenv("LANGSMITH_API_KEY")))

    state = {
       "user_query":"Analyze MSFT revenue and total assets",
       "ticker":"MSFT"
    }

    result = graph.invoke(
                 state,
                 config={
                     "run_name":"Financial Research Worfkflow",
                     "tags": ["finance", "multi-agent"],
                     "metadata":{
                         "application":"Finance Research System",
                         "version":"1.0"
                     }
                 }
             ) 
    print(result)



run_graph()