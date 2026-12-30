
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from src.data_collection.logging_config import logger

load_dotenv()


class Base(DeclarativeBase):
    pass


class DatabaseManager:

    def __init__(self):

        self.database_url = os.getenv("DATABASE_URL")

        if not self.database_url:
            raise ValueError(
                "DATABASE_URL environment variable is missing"
            )

        # Support Render PostgreSQL URL format
        if self.database_url.startswith("postgres://"):
           self.database_url = self.database_url.replace(
               "postgres://",
               "postgresql+psycopg2://",
                1
             )

        elif self.database_url.startswith("postgresql://"):
           self.database_url = self.database_url.replace(
                "postgresql://",
                 "postgresql+psycopg2://",
                 1
            )

        self.engine = None
        self.SessionLocal = None

        self._create_engine()

    def _create_engine(self):

        try:
            self.engine = create_engine(
                self.database_url,
                echo=False,
                pool_pre_ping=True,
                pool_recycle=300
            )

            self.SessionLocal = sessionmaker(
                bind=self.engine,
                autocommit=False,
                autoflush=False
            )

            logger.info("Database engine created successfully")

        except Exception:
            logger.exception("Failed to create database engine")
            raise

    def get_session(self):

        if self.SessionLocal is None:
            raise RuntimeError(
                "Database session is not initialized"
            )

        return self.SessionLocal()

    def test_connection(self):

        try:
            with self.engine.connect() as connection:
                connection.execute(text("SELECT 1"))

            logger.info("PostgreSQL connection successful")
            return True

        except Exception:
            logger.exception("PostgreSQL connection test failed")
            raise

    def close_connection(self):

        if self.engine is not None:
            self.engine.dispose()
            logger.info("Database connection closed")
