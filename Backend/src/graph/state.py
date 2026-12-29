from typing import TypedDict

class FinanceState(TypedDict,total=False):

    user_query:str

    ticker:str

    route:str

    fundamental_data:dict

    technical_data:dict

    report: dict

    error:str