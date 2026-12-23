from src.graph.state import FinanceState

from src.agents.fundamental_agent import FundamentalAgent
from src.agents.technical_agent import TechnicalAgent

from src.data_collection.logging_config import logger
from src.graph.router import FinanceQueryRouter


fundamental_agent = FundamentalAgent()
technical_agent = TechnicalAgent()
query_router = FinanceQueryRouter()

def fundamental_node(state:FinanceState):

    logger.info("fundamental node started")

    question =state['user_query']

    ticker = state.get("ticker")

    if ticker:

        question= f"{question} \n company ticker:{ticker}"


    result =fundamental_agent.run(question)

    logger.info("fundamental node completed")
    return {
        "fundamental_data":result
    }

def technical_node(state:FinanceState):

    logger.info("technical node started")

    question = state["user_query"]

    ticker = state.get("ticker")

    if ticker:

        question = f"{question} \n company ticker:{ticker}"


    result = technical_agent.run(question)

    logger.info("technical node completed")     


    return {
        "technical_data":result
    }



def route_node(state:FinanceState):

    logger.info("query router started")

    question = state["user_query"]

    ##route send the query to the llm
    route = query_router.route(question)

    logger.info(f"selected route:{route}")

    return{
        "route":route
    }



def report_generator_node(state: FinanceState):

    logger.info("Report generator started")

    user_query = state.get("user_query")
    ticker = state.get("ticker")
    fundamental_data = state.get("fundamental_data")
    technical_data = state.get("technical_data")

    report={
        "user_query":user_query,
        "ticker":ticker,
        "fundamental_analysis":fundamental_data,
        "technical_analysis":technical_data,
        "summary":None
    }

    logger.info("financial final report generated succesfully")

    return{
        "report":report
    }
