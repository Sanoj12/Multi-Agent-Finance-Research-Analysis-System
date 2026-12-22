from langchain_core.tools import tool

from src.services.company_data_services import CompanyDataService
from src.data_collection.logging_config import logger


class TechnicalTool:

    def __init__(self):
        self.company_service = CompanyDataService()

    def get_technical_data(self, ticker: str) -> str:
        """
        Retrieve technical stock data for a company.

        Args:
            ticker: Stock ticker symbol, such as AAPL.
        """

        logger.info(f"Technical tool started for {ticker}")

        data = self.company_service.get_company_data(ticker)

        if data is None:
            logger.warning(f"Technical data unavailable for {ticker}")
            return f"Technical data not available for {ticker}"

        return str(data)

    def get_tools(self):
        return [tool(self.get_technical_data)]