import logging
from src.data_collection.fundamental_data_collection import FundamentalDataCollector
from src.data_collection.technical_data_collection import TechnicalDataCollector
from src.data_collection.logging_config import logger
from src.data_validation.validator import Validator

from src.database.database_operations import DatabaseOperations

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


#create object

ticker ="MSFT"

fundamental_collection = FundamentalDataCollector(ticker)

technical_collection = TechnicalDataCollector(ticker)



company_info = fundamental_collection.get_company_info()

#fundamental_collection.save_company_info(company_info)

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

is_valid = validation_manager.validate_all()


if is_valid:

        logger.info("Data validation successful")

      

        db = DatabaseOperations()

        try:

            db.insert_company_info(company_info)

            db.insert_income_statement(ticker, income)

            db.insert_balance_sheet(ticker, balance_sheet)

            db.insert_cash_flow(ticker, cash_flow_statement)

            db.insert_stock_data(ticker, stock_data)

            logger.info("Database insertion process completed")

        finally:

            db.close_connection()

else:

        logger.error(
            "Data validation failed. Database insertion skipped."
        )

