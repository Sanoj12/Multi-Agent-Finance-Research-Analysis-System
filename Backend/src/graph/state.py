from typing import TypedDict

class FinanceState(TypedDict,total=False):

    user_query:str

    ticker:str

    fundamental_data:dict

    technical_data:dict

    final_report: str

    error:str