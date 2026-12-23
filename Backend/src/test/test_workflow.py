from dotenv import load_dotenv

import os
from src.graph.workflow import graph

load_dotenv()


def run_test(query, ticker):

    initial_state = {
        "user_query": query,
        "ticker": ticker,
        "route": None,
        "fundamental_data": None,
        "technical_data": None,
        "report": None
    }


    print("\n========== LANGSMITH CONFIG ==========")
    print("Tracing:", os.getenv("LANGSMITH_TRACING"))
    print("Project:", os.getenv("LANGSMITH_PROJECT"))
    print("API Key Loaded:", bool(os.getenv("LANGSMITH_API_KEY")))

    print("\n========== USER QUERY ==========")
    print(query)

    result = graph.invoke(initial_state)

    print("\n========== SELECTED ROUTE ==========")
    print(result.get("route"))

    print("\n========== FUNDAMENTAL DATA ==========")
    print(result.get("fundamental_data"))

    print("\n========== TECHNICAL DATA ==========")
    print(result.get("technical_data"))

    print("\n========== FINAL REPORT ==========")
    print(result.get("report"))

    return result


if __name__ == "__main__":

    # Test 1: Fundamental
    # run_test(
    #     "What is the total revenue of TCS?",
    #     "TCS"
    # )

    # Test 2: Technical
    # run_test(
    #     "Show historical OHLCV data of TCS",
    #     "TCS"
    # )

    # Test 3: Both
    run_test(
        "Analyse TCS financial health and stock performance",
        "TCS"
    )
