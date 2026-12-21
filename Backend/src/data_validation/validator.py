from src.data_validation.income_statement_validation import IncomeStatementValidator
from src.data_validation.balance_sheet_validation import BalanceSheetValidator
from src.data_validation.cash_flow_validation import CashFlowValidator
from src.data_validation.stock_data_validation import StockDataValidator
from src.data_validation.company_info_validation import CompanyInfoValidator

from src.data_collection.logging_config import logger


class Validator:
 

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




        
        
       def validate_all(self):

           try:

              logger.info("Starting all validations for %s", self.ticker)

              results = []

                 # Company Information
               # Add company validation methods when available

                     # Income Statement

              result= self.income_validator.check_empty_income_data()
              logger.info("income empty check:%s" ,results)
              results.append(result)

              result = self.income_validator.check_missing_income_data()
              logger.info("income missing value checking:%s",result)
              results.append(result)


               
              result = self.income_validator.check_income_duplicate_index()
              logger.info("Income duplicate index: %s", result)
              results.append(result)

              result = self.income_validator.check_income_duplicate_columns()
              logger.info("Income duplicate columns: %s", result)
              results.append(result)


              
              logger.info("Income statement validation completed")

                    # Balance Sheet

               # Balance Sheet
              result = self.balance_sheet_validator.check_empty_balance_sheet_data()
              logger.info("Balance empty check: %s", result)
              results.append(result)

              result = self.balance_sheet_validator.check_missing_balance_sheet_data()
              logger.info("Balance missing check: %s", result)
              results.append(result)

              result = self.balance_sheet_validator.check_balance_sheet_duplicate_index()
              logger.info("Balance duplicate index: %s", result)
              results.append(result)

              result = self.balance_sheet_validator.check_balance_sheet_duplicate_columns()
              logger.info("Balance duplicate columns: %s", result)
              results.append(result)

        # Cash Flow
              result = self.cash_flow_validator.check_empty_cash_flow_data()
              logger.info("Cash flow empty check: %s", result)
              results.append(result)

              result = self.cash_flow_validator.check_missing_cash_flow_data()
              logger.info("Cash flow missing check: %s", result)
              results.append(result)

              result = self.cash_flow_validator.check_cash_flow_duplicate_index()
              logger.info("Cash flow duplicate index: %s", result)
              results.append(result)

              result = self.cash_flow_validator.check_cash_flow_duplicate_columns()
              logger.info("Cash flow duplicate columns: %s", result)
              results.append(result)

        # Stock Data
              result = self.stock_data_validator.check_empty_OHLCV_data()
              logger.info("Stock empty check: %s", result)
              results.append(result)

              result = self.stock_data_validator.check_missing_OHLCV_data()
              logger.info("Stock missing check: %s", result)
              results.append(result)

              result = self.stock_data_validator.check_OHLCV_duplicate_index()
              logger.info("Stock duplicate index: %s", result)
              results.append(result)

              result = self.stock_data_validator.check_OHLCV_duplicate_columns()
              logger.info("Stock duplicate columns: %s", result)
              results.append(result)

              logger.info("All validations completed for %s", self.ticker)

                  # Final validation result

              is_valid = all(results)

              logger.info("All validation results: %s", results)

              logger.info("Final validation result: %s", is_valid)


              return is_valid

           except Exception:

              logger.exception("All data validation failed")

              return False
