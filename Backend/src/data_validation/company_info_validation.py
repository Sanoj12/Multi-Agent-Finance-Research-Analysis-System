from src.data_collection.logging_config import logger
from src.data_validation.common_validation import CommonDataValidator
import pandas as pd


class CompanyInfoValidator:

   

        def __init__(self,file_path,ticker):

            self.file_path = file_path
            self.df = None
            self.ticker=ticker
            self.validator= None
            logger.info("Company Info Validator initialized:%s",ticker)


        def load_data(self):

            try:

                self.df = pd.read_csv(self.file_path)

                self.validator = CommonDataValidator(self.df)

                logger.info("company information loaded successfully")

                return True

            except Exception as e:

                logger.exception("company info loading failed")



        def validate_columns(self):

            try:

                required_columns = ["symbol","longName"]

                missing_columns = [col for col in required_columns if col not in self.df.columns]

                if missing_columns:

                    logger.warning("missing columns:%s",missing_columns)
                    return False


                return True

            except Exception as e:

                logger.exception("columns validation failed")


        def validate_market_cap(self):

            try:

                if "MarketCap" not in self.df.columns:

                    logger.warning("marketCap unavailable")
                    return True

                market_cap = pd.to_numeric(
                    self.df["marketCap"],errors="coerce"
                )

                if market_cap.isna().any():
                    logger.warning("invalid marketcap values")

                if (market_cap < 0).any():

                    logger.warning("negative marketcap values detected")
                    return False



                logger.info("marketcap validation successful")

                return True


            except Exception as e:

                logger.exception("market capital validation failed")

                


            except Exception as e:

                logger.exception("required column validation failed")




            except Exception as e:

                logger.exception("company information laoding failed")




        def validate_company_info(self):

            logger.info("company information validation started")

            #load csv file
            if not self.load_data():
                return False

            if not self.validator.check_empty_data():
                return False

            if not self.validator.check_duplicate_columns():
                return False


            if not self.validate_columns():
                return False


            if not self.validate_market_cap():
                return False


            logger.info("company information validate completed successfully")

            return True
            