from src.graph.state import FinanceState


from langchain_groq import ChatGroq

from src.prompts.report_prompt import get_report_prompt
from src.agents.fundamental_agent import FundamentalAgent
from src.agents.technical_agent import TechnicalAgent

from src.data_collection.logging_config import logger
from src.graph.router import FinanceQueryRouter


fundamental_agent = FundamentalAgent()
technical_agent = TechnicalAgent()
query_router = FinanceQueryRouter()



summary_llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2
)


def fundamental_node(state:FinanceState):

    logger.info("fundamental node started")

    

    ticker = state.get("ticker")

    ##financial data

    data = fundamental_agent.get_data(ticker)




    result = fundamental_agent.run(
        state["user_query"]
    )

    logger.info("fundamental node completed")
    return {
        "fundamental_data":data,
        "fundamental_analysis":result
    }

def technical_node(state:FinanceState):

    logger.info("technical node started")

    

    ticker = state.get("ticker")

     ##orginal data for grpahical reperesentation
    data = technical_agent.get_data(ticker)

    ##agent result text response
    result = technical_agent.run(state["user_query"])

    logger.info("technical node completed")     


    return {
        "technical_data":data,
        "technical_analysis":result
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

    prompt = get_report_prompt(
        user_query= state["user_query"],
        route = state["route"],
        fundamental_data=state.get("fundamental_data"),
        technical_data = state.get("technical_data")
    )
    summary = summary_llm.invoke(prompt).content

    report={
       
        
        "summary":summary
    }

    logger.info("financial final report generated succesfully")

    return{
        "report":report
    }
