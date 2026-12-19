from src.data_validation.income_statement_validation import IncomeStatementValidator
from src.data_validation.balance_sheet_validation import BalanceSheetValidator
from src.data_validation.cash_flow_validation import CashFlowValidator
from src.data_validation.stock_data_validation import StockDataValidator
from src.data_validation.company_info_validation import CompanyInfoValidator

from src.data_collection.logging_config import logger


class Validator:
    try:

       def __init__(self,ticker,company_info,income_statement,balance_sheet,cash_flow,stock_data):

           try:
               
               self.ticker=ticker

               self.company_info = company_info
               self.income_statement=income_statement
               self.balance_sheet = balance_sheet
               self.cash_flow = cash_flow
               self.stock_data = stock_data


               self.company_info_validator = CompanyInfoValidator(self.company_info ,self.ticker)

               self.income_validator = IncomeStatementValidator(self.income_statement,self.ticker)

               self.balance_sheet_validator = BalanceSheetValidator(self.balance_sheet,self.ticker)

               self.cash_flow_validator = CashFlowValidator(self.cash_flow,self.ticker)

               self.stock_data_validator = StockDataValidator(self.stock_data,self.ticker)

               logger.info("Validation Manager initialized for %s", ticker)

           except Exception as e:
               logger.exception("validator initialized failed") 


        ####validate all
       def validate_all(self):
           try:

               logger.info("Starting all validations for %s", self.ticker)

               ##company information 
        

               ##income statement

               self.income_validator.check_empty_income_data()
               self.income_validator.check_missing_income_data()
               self.income_validator.check_income_duplicate_index()
               self.income_validator.check_income_duplicate_columns()

               logger.info("income statement validation completed")

               ####Balance sheetr
               self.balance_sheet_validator.check_empty_balance_sheet_data()
               self.balance_sheet_validator.check_missing_balance_sheet_data()
               self.balance_sheet_validator.check_balance_sheet_duplicate_index()
               self.balance_sheet_validator.check_balance_sheet_duplicate_columns()

               logger.info("balance sheet daata validation completed")

               #E##cash flow statement

               self.cash_flow_validator.check_empty_cash_flow_data()
               self.cash_flow_validator.check_missing_cash_flow_data()
               self.cash_flow_validator.check_cash_flow_duplicate_index()
               self.cash_flow_validator.check_cash_flow_duplicate_columns()

               logger.info("cash flow statement validation completed")


               ###stock ohlcv data

               self.stock_data_validator.check_empty_OHLCV_data()
               self.stock_data_validator.check_missing_OHLCV_data()
               self.stock_data_validator.check_OHLCV_duplicate_index()
               self.stock_data_validator.check_OHLCV_duplicate_columns()

               logger.info("All validations completed for %s", self.ticker)


           except Exception as e:

               logger.exception("all data validate is failed")
           

    except Exception as e:

        logger.exception("all validation failed")