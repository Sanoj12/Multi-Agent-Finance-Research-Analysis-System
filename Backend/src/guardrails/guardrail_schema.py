from typing import Literal
from pydantic import BaseModel,Field


from src.prompts.guardrails_prompt import GUARDRAIL_PROMPT

class GuardrailDecision(BaseModel):

    status: Literal[
        "ALLOW",
        "REJECT",
        "CLARIFY"
    ] = Field(description="guardrail decision")

    reason:str = Field(description="reason for the decision")

    message:str = Field(description="message to show the user")