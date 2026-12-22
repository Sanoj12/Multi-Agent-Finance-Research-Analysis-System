from src.llm.llm_config import LLMConfig
from src.agents.fundamental_agent import FundamentalAgent




agent  = FundamentalAgent()

question ="Analyze the balance sheet of apple"

response = agent.run(question)

print(response)