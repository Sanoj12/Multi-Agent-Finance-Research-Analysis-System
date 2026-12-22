from langchain_groq import ChatGroq
from dotenv import load_dotenv


class LLMConfig:

    def __init__(self):

        load_dotenv()

        self.llm = ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=0,
            max_retries=2
        )

    def get_llm(self):
        return self.llm
