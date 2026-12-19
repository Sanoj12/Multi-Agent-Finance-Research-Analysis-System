import logging
from src.data_collection.fundamental_data_collection import FundamentalDataCollector
from src.data_collection.technical_data_collection import TechnicalDataCollector

from src.data_validation.validator import Validator


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


#create object

ticker ="MSFT"

fundamental_collection = FundamentalDataCollector(ticker)

technical_collection = TechnicalDataCollector(ticker)



company_info = fundamental_collection.get_company_info()

fundamental_collection.save_company_info(company_info)

#print(company_info)


income = fundamental_collection.get_income_statement()

#print(income)


balance_sheet = fundamental_collection.get_balance_sheet()
#print(balance_sheet)



cash_flow_statement = fundamental_collection.get_cash_flow_statement()
#print(cash_flow_statement)




stock_data = technical_collection.get_ohlcv_historial_data()


validation_manager = Validator(
    ticker=ticker,
    company_info=company_info,
    income_statement= income,
    balance_sheet=balance_sheet,
    cash_flow =cash_flow_statement,
    stock_data =stock_data
)

validation_manager.validate_all()