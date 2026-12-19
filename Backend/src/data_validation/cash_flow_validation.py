from src.data_collection.logging_config import logger
from src.data_validation.common_validation import CommonDataValidator
import pandas as pd
import numpy as np


class CashFlowValidator:

    try:

        def __init__(self,data,ticker):

             self.data=data
             self.ticker = ticker
             self.validator = CommonDataValidator(data)

             logger.info("Cash flow  Validator initialized for %s",self.ticker)
                     


        #check empty data
        def check_empty_cash_flow_data(self):

            try:
                logger.info("%s Cash Flow Statement empty data checking started..",self.ticker)

                return self.validator.check_empty_data()


            except Exception as e:

                logger.exception("Cash Flow Statement empty data checking failed")



        ##check missing data

        def check_missing_cash_flow_data(self):

            try:

                logger.info("Cash Flow Statement data missing value checking started...")

                return self.validator.check_missing_values()


            except Exception as e:

                logger.exception("Cash Flow Statement data missing value checking failed")




        ##check duplicate index

        def check_cash_flow_duplicate_index(self):

            try:
                logger.info("Cash Flow Statement data duplicate index checking started..")

                return self.validator.check_duplicate_index()


            except Exception as e:

                logger.exception("Cash Flow Statement data duplicate index checking failed")


        ####check duplicate columns
        def check_cash_flow_duplicate_columns(self):

            try:

                logger.info("Cash Flow Statement data duplicate columns checking started..")

                return self.validator.check_duplicate_columns()


            except Exception as e:

                logger.exception("Cash Flow Statement data duplicate columns checking failed..")
        
    except Exception as e:

        logger.exception("Cash Flow Statement validation failed")

