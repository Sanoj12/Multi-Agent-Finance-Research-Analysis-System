from src.data_collection.logging_config import logger
import pandas as pd



class CommonDataValidator:

    def __init__(self,data):

        self.data = data

        


    ##check data availability

    def check_empty_data(self):

        try:

            logger.info("starting data validation")

            if self.data is None or  self.data.empty:

                logger.warning("data is empty")

                return False

            logger.info("data is available")

            return True


        except Exception as e:

            logger.exception("error getting check data is empty")


    ### check the missing values
    def check_missing_values(self):

        try:

            logger.info("data missing values checking started..")

            missing = self.data.isnull().sum()

            missing = missing[missing > 0]

            if not missing.empty:
                logger.warning("Missing values detected: %s",missing)
                
            else:

                logger.info("missing values are not found")
            return True
            


        except Exception as e:

            logger.exception("data missing values checking failed")
            return False

    ##check duplicates

    def check_duplicate_index(self):

        try:

            logger.info("duplicate index checking started..")

            duplicates= self.data.index.duplicated().sum()

            if duplicates > 0:

                logger.warning("duplicates values are detected:%s",duplicates)

                return False

            logger.info("no duplicate values found")

            return True


        except Exception as e:

            logger.exception("data duplicate index checking failed")

            return False
    def check_duplicate_columns(self):

        try:

            logger.info("duplicate columns checking started..")

            duplicates_columns = self.data.columns.duplicated().sum()

            if  duplicates_columns > 0:

                logger.warning("duplicate columns detected:%s",duplicates_columns)

                return False


            logger.info("no duplicate columns are found")

            return True


        except Exception as e:

            logger.exception("duplicate columns checking failec")
            return False