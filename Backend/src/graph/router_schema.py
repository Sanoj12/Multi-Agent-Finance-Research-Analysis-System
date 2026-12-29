from pydantic import BaseModel,Field
from typing import Literal

class RouterDecision(BaseModel):

    route:Literal[
        "fundamental",
        "technical",
        "both",
        "none"
    ] = Field(description="select the correct finance agent based on the user's query")