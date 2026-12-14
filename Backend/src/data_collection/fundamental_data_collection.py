from src.data_collection.logging_config import logger
import yfinance as yf
from pathlib import Path
import pandas as pd

class FundamentalDataCollector:

    def __init__(self,ticker):
         
         self.ticker=ticker
         self.stock =yf.Ticker(ticker)
         logger.info("Collector initialized: %s", ticker)




    #company info
    def get_company_info(self):

         try:
             logger.info("company info collecting started..")

             data = self.stock.info

             if not data:
                 logger.warning("company information is unavailable")

                 return None

             logger.info("company info collected successfully")

             return data
    
      
         except Exception as e:
            
            logger.exception("company info collection failed")
            return None


    ####save company info

    def save_company_info(self,data):
        try:
            logger.info("company info saving started....")

            if not data:
                logger.warning("company information not available to save")
                return None

            

            folder = Path("src/data_collection/data/company_info")
            folder.mkdir(parents=True,exist_ok=True)

            file_path = folder/ f"{self.ticker}_info.csv"

            df = pd.DataFrame(
               list(data.items()),
               columns=["Parameter", "Value"]
             )

            df.to_csv(file_path,index=False)

            logger.info("company info saved:%s",file_path)


        except Exception as e:
            logger.exception("failed to save company info")




    ##income statement

    def get_income_statement(self):

        try:

            logger.info("company income statement collecting started...")

            data = self.stock.get_income_stmt(as_dict=False,freq="yearly")

            #if not data:
            if data is None:

                logger.warning("data is not available or empty")

                return None

            return data



        except Exception as e:

            logger.exception("company income statement collecting failed")


  



    ### balance sheet
    def get_balance_sheet(self):

        try:

            logger.info("company balance sheet data collecting started..")

            data = self.stock.get_balance_sheet(as_dict=False,freq='yearly')

            if data is None:

                logger.warning("company balance sheet data is unavailable")


            return data



        except Exception as e:

            logger.exception("company balance sheet data collection failed.")


    


    def get_cash_flow_statement(self):

        try:
            logger.info("company cash flow statement data collecting started....")

            data = self.stock.get_cashflow(as_dict=False, freq='yearly')

            if data is None:

                logger.warning("cash statement data is unavailable")

                return None

            return data


        except Exception as e:

            logger.exception("company cash flow statement data collection failed..")



