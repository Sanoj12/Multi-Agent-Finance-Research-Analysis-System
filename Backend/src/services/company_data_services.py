
from sqlalchemy import select

from src.database.connection import DatabaseManager
from src.database.database_operations import DatabaseOperations


from src.database.models.company_info_model import CompanyInfo
from src.database.models.income_statement_model import IncomeStatement
from src.database.models.balance_sheet_model import BalanceSheet
from src.database.models.cash_flow_model import CashFlow
from src.database.models.stock_data_model import StockPrice

from src.data_collection.fundamental_data_collection import FundamentalDataCollector
from src.data_collection.technical_data_collection import TechnicalDataCollector
from src.data_collection.logging_config import logger


class CompanyDataService:

    def __init__(self):
        self.db = DatabaseManager()
        self.storage = DatabaseOperations()

    # Check whether company exists
    def check_company_exists(self, ticker):

        session = self.db.get_session()

        try:
            logger.info(f"Checking company: {ticker}")

            query = select(CompanyInfo).where(
                CompanyInfo.symbol == ticker
            )

            company = session.execute(query).scalar_one_or_none()

            if company is None:
                logger.warning(f"{ticker} does not exist")
                return None

            return company

        except Exception:
            logger.exception("Company checking failed")
            raise

        finally:
            session.close()

    # Convert company object into dictionary
    def company_to_dict(self, company):

        return {
            "id": company.id,
            "symbol": company.symbol,
            "longName": company.longName,
            "sector": company.sector,
            "industry": company.industry
        }

    # Retrieve complete company data from database
    def get_company_data_from_db(self, ticker):

        session = self.db.get_session()

        try:
            logger.info("Database data retrieval started")

            company = session.execute(
                select(CompanyInfo).where(
                    CompanyInfo.symbol == ticker
                )
            ).scalar_one_or_none()

            if company is None:
                logger.warning(f"{ticker} not found in database")
                return None

            company_id = company.id

            income = session.scalars(
                select(IncomeStatement).where(
                    IncomeStatement.company_id == company_id
                )
            ).all()

            balance = session.scalars(
                select(BalanceSheet).where(
                    BalanceSheet.company_id == company_id
                )
            ).all()

            cash = session.scalars(
                select(CashFlow).where(
                    CashFlow.company_id == company_id
                )
            ).all()

            stock = session.scalars(
                select(StockPrice)
                .where(StockPrice.company_id == company_id)
                .order_by(StockPrice.report_date.desc())
                .limit(100)
            ).all()

            income_data = [
                {
                    "report_date": str(record.report_date),
                    "operating_revenue": (
                        float(record.operating_revenue)
                        if record.operating_revenue is not None
                        else None
                    ),
                    "gross_profit": str(record.gross_profit),
                    "operating_income": str(record.operating_income),
                    "net_income": (
                        float(record.net_income)
                        if record.net_income is not None
                        else None
                    ),
                }
                for record in income
            ]

            balance_data = [
                {
                    "report_date": str(record.report_date),
                    "total_assets": (
                        float(record.total_assets)
                        if record.total_assets is not None
                        else None
                    ),
                    "total_liabilities": str(record.total_liabilities),
                    "cash": str(record.cash),
                    "total_debt": str(record.total_debt),
                    "stockholders_equity": str(record.stockholders_equity)
                }
                for record in balance
            ]

            cash_data = [
                {
                    "report_date": str(record.report_date),
                    "operating_cash_flow": str(record.operating_cash_flow),
                    "investing_cash_flow": str(record.investing_cash_flow),
                    "financing_cash_flow": str(record.financing_cash_flow),
                    "capital_expenditure": str(record.capital_expenditure)
                }
                for record in cash
            ]

            stock_data = []

 
            for record in stock:

    
                if any(value is None for value in [
                  record.open,
                 record.high,
                 record.low,
                 record.close,
                 record.volume
                ]):
                 continue

                stock_data.append({
                    "report_date": str(record.report_date),
                    "open": float(record.open),
                    "high": float(record.high),
                    "low": float(record.low),
                    "close": float(record.close),
                    "volume": int(record.volume),
                })


                stock_data.reverse()
       
                return {
                    "company_info": self.company_to_dict(company),
                    "income_statement": income_data,
                    "balance_sheet": balance_data,
                     "cash_flow": cash_data,
                     "stock_data": stock_data
                }

        except Exception:
            logger.exception("Database retrieval failed")
            raise

        finally:
            session.close()



     ##save company data 
        # Save company data
    def save_company_data(self, company_info, income_statement, balance_sheet, cash_flow, stock_data):

        storage = DatabaseOperations()

        try:
            logger.info("Saving company data to PostgreSQL")

            ticker = company_info["symbol"]

            # Save company information
            if not storage.insert_company_info(company_info):
                raise Exception("Company information insertion failed")

            # Save income statement
            if income_statement is not None:
                if not storage.insert_income_statement(ticker, income_statement):
                    raise Exception("Income statement insertion failed")

            # Save balance sheet
            if balance_sheet is not None:
                if not storage.insert_balance_sheet(ticker, balance_sheet):
                    raise Exception("Balance sheet insertion failed")

            # Save cash flow
            if cash_flow is not None:
                if not storage.insert_cash_flow(ticker, cash_flow):
                    raise Exception("Cash flow insertion failed")

            # Save stock data
            if stock_data is not None:
                if not storage.insert_stock_data(ticker, stock_data):
                    raise Exception("Stock data insertion failed")

            logger.info(f"{ticker} data saved successfully")

            return True

        except Exception:
            logger.exception("Company data storage failed")
            raise

        finally:
            storage.close_connection()
    # Complete company data for fundamental analysis
    def get_company_data(self, ticker):

        try:
            logger.info("Company data service started")

            company_data = self.get_company_data_from_db(ticker)

            if company_data is not None:
                return company_data

            logger.warning(f"{ticker} not found in database. Fetching from API")

            ###fetch from yfinance pai
            collector = FundamentalDataCollector(ticker)

            company_info = collector.get_company_info()

            if company_info is None:
                return None

            income_statement = collector.get_income_statement()
            balance_sheet = collector.get_balance_sheet()
            cash_flow = collector.get_cash_flow_statement()

            technical_collector = TechnicalDataCollector(ticker)

            stock_data = technical_collector.get_ohlcv_historial_data()


            ##save collected data to postgresql
            self.save_company_data(company_info,income_statement,balance_sheet,cash_flow,stock_data)
            return {
                "company_info": company_info,
                "income_statement": income_statement,
                "balance_sheet": balance_sheet,
                "cash_flow": cash_flow,
                "stock_data": stock_data
            }

        except Exception:
            logger.exception("Company data fetching failed")
            raise

    # NEW: Technical-only data retrieval
    def get_technical_data(self, ticker):

        session = self.db.get_session()

        try:
            logger.info(f"Technical data retrieval started for {ticker}")

            company = session.execute(
                select(CompanyInfo).where(
                    CompanyInfo.symbol == ticker
                )
            ).scalar_one_or_none()

            if company is not None:

                stock = session.scalars(
                    select(StockPrice)
                    .where(StockPrice.company_id == company.id)
                    .order_by(StockPrice.report_date.desc())
                    .limit(100)
                ).all()

                if stock:

                    stock_data = [
                        {
                            "date": str(record.report_date),
                            "open": float(record.open) if record.open is not None else None,
                            "high": float(record.high) if record.high is not None else None,
                            "low": float(record.low) if record.low is not None else None,

                            "close": float(record.close) if record.close is not None else None,

                            "volume": int(record.volume) if record.volume is not None else None
                        }
                        for record in stock
                    ]

                    stock_data.reverse()

                    logger.info(
                        f"Technical data retrieved from database for {ticker}"
                    )

                    return stock_data

        except Exception:
            logger.exception("Technical data database retrieval failed")
            raise

        finally:
            session.close()

        # API fallback
        logger.warning(f"{ticker} not found in database. Fetching technical data from API")

        collector = TechnicalDataCollector(ticker)

        return collector.get_ohlcv_historial_data()
