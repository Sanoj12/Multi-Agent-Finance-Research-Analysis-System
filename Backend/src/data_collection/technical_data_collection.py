from src.data_collection.logging_config import logger
import yfinance as yf
import pandas as pd
from pathlib import Path


class TechnicalDataCollector:

      def __init__(self,ticker):
         
         self.ticker=ticker
         self.stock =yf.Ticker(ticker)
         logger.info("Collector initialized: %s", ticker)


      def get_ohlcv_historial_data(self):

           try:

                logger.info("company ohlcv data collecting started...")

                data = self.stock.history()

                if data is None:

                     logger.warning("historical data is unnavailable")

                     return None

                return data



           except Exception as e:

                logger.exception("company ohlcv historical data collection failed")

