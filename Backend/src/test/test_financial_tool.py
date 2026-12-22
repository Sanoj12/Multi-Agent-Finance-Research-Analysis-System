from src.tools.fundamental_tools import FundamentalTool
from src.tools.technical_tools import TechnicalTool



def test_financial_tools():

    fundamental = FundamentalTool()
    technical = TechnicalTool()

    fundamental_tools = fundamental.get_tools()
    technical_tools = technical.get_tools


    for item in fundamental_tools:
        print("Name:", item.name)
        print("Description:", item.description)
        print("Arguments:", item.args)


test_financial_tools()