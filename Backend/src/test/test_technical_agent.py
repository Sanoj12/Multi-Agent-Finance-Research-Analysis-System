from src.llm.llm_config import LLMConfig
from src.agents.technical_agent import TechnicalAgent


agent = TechnicalAgent()


question = "Analyze the recent price movement of Google stock."


response =agent.run(question)

print(response)