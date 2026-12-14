import logging
from src.data_collection.fundamental_data_collection import FundamentalDataCollector
from src.data_collection.technical_data_collection import TechnicalDataCollector


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


#create object

fundamental_collection = FundamentalDataCollector("AAPL")

technical_collection = TechnicalDataCollector("AAPL")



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


