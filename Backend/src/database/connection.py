import os
from src.data_collection.logging_config import logger

from dotenv import load_dotenv

from sqlalchemy import create_engine,text
from sqlalchemy.orm import sessionmaker,DeclarativeBase


load_dotenv()


class Base(DeclarativeBase):
    pass


class DatabaseManager:
    

        def __init__(self):

            self.database_url = os.getenv("DATABASE_URL")

            if not self.database_url:
                logger.warning("DATABASE URL not found in .env file")

            self.engine = None
            self.SessionLocal= None

            self._create_engine()


        def _create_engine(self):

            try:
               ##create engine
                self.engine = create_engine(
                    self.database_url,
                    echo = True,
                    pool_pre_ping=True
                )

                ##session maker
                self.SessionLocal = sessionmaker(
                    bind = self.engine
                )

                logger.info("database engine created successfully")

            

            except Exception as e:

                logger.exception("failed to create database engine")
    
        def get_session(self):


            if self.SessionLocal is None:
                
                raise RuntimeError("database session is not initialized")
                
                
            return self.SessionLocal()


        def close_connection(self):

           if self.engine is not None:

              self.engine.dispose()
              logger.info("database engine connection closed")

