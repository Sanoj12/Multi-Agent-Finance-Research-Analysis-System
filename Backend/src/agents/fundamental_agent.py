from src.prompts.fundamental_prompt import FUNDAMENTAL_AGENT_PROMPT
from langchain.agents import create_agent
from src.tools.fundamental_tools import FundamentalTool
from src.llm.llm_config import LLMConfig

from src.data_collection.logging_config import logger


class FundamentalAgent:

    def __init__(self):

        llm_config = LLMConfig()

        self.llm = llm_config.get_llm()


        fundamental_tool =FundamentalTool()

        self.tool = fundamental_tool.get_tools()

        ##reuse company service 
        self.company_service = fundamental_tool.company_service

        self.agent = create_agent(
            model =self.llm,
            tools=self.tool,
            system_prompt = FUNDAMENTAL_AGENT_PROMPT
        )

    ##retrive actual numerical data
    def get_data(self,ticker):
        return self.company_service.get_company_data(ticker)


    
    def run(self,question):

        try:

            result = self.agent.invoke({
                "messages":[
                    {"role" :"user" , "content":question}
                ]
            })


            return result["messages"][-1].content



        except Exception as e:

            logger.exception("fundamental agent run failed")
