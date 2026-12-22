
from langchain_core.messages import SystemMessage, HumanMessage

from src.prompts.guardrails_prompt import GUARDRAIL_PROMPT
from src.guardrails.guardrail_schema import GuardrailDecision


class LLMGuardrail:

    def __init__(self, llm):

        self.llm = llm.with_structured_output(
            GuardrailDecision
        )

    def validate(self, query: str):

        messages = [
            SystemMessage(content=GUARDRAIL_PROMPT),
            HumanMessage(content=query)
        ]

        result = self.llm.invoke(messages)

        return result.model_dump()
