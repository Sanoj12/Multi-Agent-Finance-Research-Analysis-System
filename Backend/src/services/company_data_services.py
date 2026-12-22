
from sqlalchemy import select

from src.database.connection import DatabaseManager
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
                    "operating_revenue": str(record.operating_revenue),
                    "gross_profit": str(record.gross_profit),
                    "operating_income": str(record.operating_income),
                    "net_income": str(record.net_income)
                }
                for record in income
            ]

            balance_data = [
                {
                    "report_date": str(record.report_date),
                    "total_assets": str(record.total_assets),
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

            stock_data = [
                {
                    "report_date": str(record.report_date),
                    "open": str(record.open),
                    "high": str(record.high),
                    "low": str(record.low),
                    "close": str(record.close),
                    "volume": record.volume
                }
                for record in stock
            ]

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

    # Complete company data for fundamental analysis
    def get_company_data(self, ticker):

        try:
            logger.info("Company data service started")

            company_data = self.get_company_data_from_db(ticker)

            if company_data is not None:
                return company_data

            logger.warning(f"{ticker} not found in database. Fetching from API")

            collector = FundamentalDataCollector(ticker)

            company_info = collector.get_company_info()

            if company_info is None:
                return None

            income_statement = collector.get_income_statement()
            balance_sheet = collector.get_balance_sheet()
            cash_flow = collector.get_cash_flow_statement()

            technical_collector = TechnicalDataCollector(ticker)

            stock_data = technical_collector.get_ohlcv_historial_data()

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
                            "open": float(record.open),
                            "high": float(record.high),
                            "low": float(record.low),
                            "close": float(record.close),
                            "volume": record.volume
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
