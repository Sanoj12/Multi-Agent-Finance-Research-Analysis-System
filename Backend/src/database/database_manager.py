import Backend.src.database.models
from src.data_collection.logging_config import logger
from src.database.connection import Base,DatabaseManager 



class TableManager:

    def __init__(self):
        self.db = DatabaseManager()

    def create_tables(self):

        try:

            logger.info("daatabase table creation started")

            Base.metadata.create_all(bind=self.db.engine)

            logger.info("table creation successfully")

            return True


        except Exception as e:

            logger.exception("database tables creation failed")
            return False

    def close_connection(self):

      self.db.close_connection()