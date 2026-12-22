from src.llm.llm_config import LLMConfig
from src.graph.router_schema import RouterDecision
from src.prompts.query_router_prompt import ROUTER_PROMPT



class FinanceQueryRouter:

    def __init__(self):

        llm_config = LLMConfig()

        self.llm = llm_config.get_llm()


        self.router_llm = self.llm.with_structured_output(
            RouterDecision
        )


    def routes(self,question):

        result = self.router_llm.invoke([
            {
               "role":"system",
               "content":ROUTER_PROMPT 
            },
            {
                "role":"user",
                "content":question
            }
        ])

        return result.route
