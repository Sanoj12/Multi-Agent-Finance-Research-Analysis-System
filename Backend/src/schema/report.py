from pydantic import BaseModel
from typing import List

class FinancialFinding(BaseModel):

    metric:str
    current_value:str
    previous_value:str
    change:str
    observation:str

##complete report 
class FinancialReport(BaseModel):

    summary:str
    financial_findings:List[FinancialFinding]
