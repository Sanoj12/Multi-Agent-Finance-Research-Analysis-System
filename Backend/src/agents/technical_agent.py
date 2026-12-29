from src.llm.llm_config import LLMConfig

from src.prompts.technical_prompt import TECHNICAL_PROMPT
from src.tools.technical_tools import TechnicalTool
from langchain.agents import create_agent

from src.data_collection.logging_config import logger



class TechnicalAgent:

    def __init__(self):

        llm_config =LLMConfig()

        self.llm = llm_config.get_llm()

        technical_tool = TechnicalTool()

        self.tool = technical_tool.get_tools()

        self.company_service = technical_tool.company_service

        self.agent = create_agent(
            model = self.llm,
            tools = self.tool,
            system_prompt = TECHNICAL_PROMPT
        )

    def get_data(self,ticker):
        return self.company_service.get_company_data(ticker)


    def run(self,question):

        try:

            logger.info(f"user question:{question}")
            logger.info(f"question length {len(question)}")
            result = self.agent.invoke({
                "messages":[
                    {"role":"user" ,"content":question}
                ]
            })
            logger.info(f"total message returned :{len(result['messages'])}")

            return result["messages"][-1].content

         
          

        except Exception as e:

            logger.exception("technical agent run failed")

            raise
