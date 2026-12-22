from langchain_core.tools import tool


from src.services.company_data_services import CompanyDataService
from src.data_collection.logging_config import logger


class FundamentalTool:

    def __init__(self):

        self.company_service = CompanyDataService()



    def get_fundamental_data(self,ticker:str) ->str:

        """
           Retrieve fundamental financial data for a company

           args:

                ticker: Stock ticker symbol, such as TCS.NS.
        
        """

        try:

            logger.info(f"Fundamental tool started for {ticker}")

            data = self.company_service.get_company_data(ticker)

            if data is None:

                logger.warning(f"financial data unavailable for {ticker}")

                return f"Financial data not available for {ticker}"

            return str(data)



        except Exception as e:

            logger.exception("fundamental tool execution failed")

            return f"unable to retrieve financial data for {ticker}"


    def get_tools(self):

        return[tool(self.get_fundamental_data)]