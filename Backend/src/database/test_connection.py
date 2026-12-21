from src.data_collection.logging_config import logger
from src.database.connection import DatabaseManager

from sqlalchemy import text



class DatabaseConnectionTest:

    def __init__(self):

        self.db = DatabaseManager()


    def test_connection(self):

        try:

            with self.db.engine.connect() as connection:

                result = connection.execute(
                    text("SELECT current_database()")
                )

                database_name = result.scalar_one()

                logger.info("Database connection successful:%s",database_name)


                return True
            



        except Exception as e:

            logger.exception("database connection testing failed")

            return False



test = DatabaseConnectionTest()

if test.test_connection():
    print("postgresql connection successfully")

else:
    print("postgresql connection failed")