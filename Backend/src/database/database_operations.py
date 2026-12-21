
import decimal
import pandas as pd

from src.database.connection import DatabaseManager
from Backend.src.database.models.company_info_model import CompanyInfo
from Backend.src.database.models.income_statement_model import IncomeStatement
from Backend.src.database.models.balance_sheet_model import BalanceSheet
from Backend.src.database.models.cash_flow_model import CashFlow
from Backend.src.database.models.stock_data_model import StockPrice
from src.data_collection.logging_config import logger


class DatabaseOperations:

    def __init__(self):

        self.db = DatabaseManager()
        self.session = self.db.get_session()


    def get_company(self, ticker):

        return self.session.query(CompanyInfo).filter_by(
            symbol=ticker
        ).first()

    def convert_decimal(self, value):

        if value is None or pd.isna(value):
            return None

        return decimal.Decimal(str(value))

    def close_connection(self):

        self.session.close()
        self.db.close_connection()

        logger.info("Database connection closed")

    
    # Company Information


    def insert_company_info(self, company_data):

        try:

            logger.info("Company information insertion started")

            existing_company = self.get_company(
                company_data["symbol"]
            )

            if existing_company:

                logger.warning("Company information already exists")
                return True

            company_data = {
                 "symbol": company_data.get("symbol"),
                 "longName": company_data.get("longName"),
                  "sector": company_data.get("sector"),
                  "industry": company_data.get("industry")
             }

            company = CompanyInfo(**company_data)

            self.session.add(company)
            self.session.commit()

            logger.info("Company information inserted successfully")

            return True

        except Exception:

            self.session.rollback()

            logger.exception("Company information insertion failed")

            return False

   
    # Income Statement
    

    def insert_income_statement(self, ticker, income_statement):

        try:

            logger.info("Income statement insertion started")

            existing_company = self.get_company(ticker)

            if existing_company is None:

                logger.warning("Company does not exist")
                return False

            records = []

            # Transpose yfinance DataFrame
            income_statement = income_statement.T

            for report_date, row in income_statement.iterrows():

                report_date = pd.Timestamp(report_date).date()

                # Check duplicate records
                existing_record = self.session.query(
                    IncomeStatement
                ).filter_by(
                    company_id=existing_company.id,
                    report_date=report_date
                ).first()

                if existing_record is not None:

                    logger.warning(
                        f"Income statement already exists: {report_date}"
                    )
                    continue

                record_data = {

                    "company_id": existing_company.id,
                    "report_date": report_date,

                    "operating_revenue": self.convert_decimal(
                        row.get("OperatingRevenue")
                    ),

                    "gross_profit": self.convert_decimal(
                        row.get("GrossProfit")
                    ),

                    "operating_income": self.convert_decimal(
                        row.get("OperatingIncome")
                    ),

                    "net_income": self.convert_decimal(
                        row.get("NetIncome")
                    ),

                    "cost_of_revenue": self.convert_decimal(
                        row.get("CostOfRevenue")
                    )
                }

                income_record = IncomeStatement(**record_data)

                records.append(income_record)

            # Insert all records together
            if not records:

                logger.info("No new income statement records to insert")
                return True

            self.session.add_all(records)
            self.session.commit()

            logger.info(
                f"{len(records)} income statement records inserted successfully"
            )

            return True

        except Exception:

            self.session.rollback()

            logger.exception("Income statement insertion failed")

            return False

    # Balance Sheet
 

    def insert_balance_sheet(self, ticker, balance_sheet):

        try:

            logger.info("Balance sheet insertion started")

            existing_company = self.get_company(ticker)

            if existing_company is None:

                logger.warning("Company does not exist")
                return False

            records = []

            # Transpose yfinance DataFrame
            balance_sheet = balance_sheet.T

            for report_date, row in balance_sheet.iterrows():

                report_date = pd.Timestamp(report_date).date()

                # Check duplicate records
                existing_record = self.session.query(
                    BalanceSheet
                ).filter_by(
                    company_id=existing_company.id,
                    report_date=report_date
                ).first()

                if existing_record is not None:

                    logger.warning(
                        f"Balance sheet already exists: {report_date}"
                    )
                    continue

                records_data = {

                    "company_id": existing_company.id,
                    "report_date": report_date,

                    "total_assets": self.convert_decimal(
                        row.get("TotalAssets")
                    ),

                    "total_liabilities": self.convert_decimal(
                        row.get("TotalLiabilities")
                    ),

                    "cash": self.convert_decimal(
                        row.get("Cash")
                    ),

                    "total_debt": self.convert_decimal(
                        row.get("TotalDept", row.get("TotalDebt"))
                    ),

                    "stockholders_equity": self.convert_decimal(
                        row.get("StockholdersEquity")
                    )
                }

                balance_sheet_record = BalanceSheet(**records_data)

                records.append(balance_sheet_record)

            if not records:

                logger.info("No new balance sheet records to insert")
                return True

            self.session.add_all(records)
            self.session.commit()

            logger.info(
                f"{len(records)} balance sheet records inserted successfully"
            )

            return True

        except Exception:

            self.session.rollback()

            logger.exception("Balance sheet insertion failed")

            return False

    
    # Cash Flow Statement
    

    def insert_cash_flow(self, ticker, cash_flow):

        try:

            logger.info("Cash flow insertion started")

            existing_company = self.get_company(ticker)

            if existing_company is None:

                logger.warning("Company does not exist")
                return False

            records = []

            # Transpose yfinance DataFrame
            cash_flow = cash_flow.T

            for report_date, row in cash_flow.iterrows():

                report_date = pd.Timestamp(report_date).date()

                # Check duplicate records
                existing_record = self.session.query(
                    CashFlow
                ).filter_by(
                    company_id=existing_company.id,
                    report_date=report_date
                ).first()

                if existing_record is not None:

                    logger.warning(
                        f"Cash flow data already exists: {report_date}"
                    )
                    continue

                record_data = {

                    "company_id": existing_company.id,
                    "report_date": report_date,

                    "operating_cash_flow": self.convert_decimal(
                        row.get("OperatingCashFlow")
                    ),

                    "investing_cash_flow": self.convert_decimal(
                        row.get("InvestingCashFlow")
                    ),

                    "financing_cash_flow": self.convert_decimal(
                        row.get("FinancingCashFlow")
                    ),

                    "capital_expenditure": self.convert_decimal(
                        row.get("CapitalExpenditure")
                    )
                }

                cash_flow_record = CashFlow(**record_data)

                records.append(cash_flow_record)

            if not records:

                logger.info("No new cash flow records to insert")
                return True

            self.session.add_all(records)
            self.session.commit()

            logger.info(
                f"{len(records)} cash flow records inserted successfully"
            )

            return True

        except Exception:

            self.session.rollback()

            logger.exception("Cash flow insertion failed")

            return False


    # Stock OHLCV Data
    

    def insert_stock_data(self, ticker, stock_data):

        try:

            logger.info("Stock data insertion started")

            existing_company = self.get_company(ticker)

            if existing_company is None:

                logger.warning("Company does not exist")
                return False

            records = []

            # Convert index into Date column
            stock_data = stock_data.reset_index()

            for _, row in stock_data.iterrows():

                report_date = pd.Timestamp(row["Date"]).date()

                # Check duplicate records
                existing_record = self.session.query(
                    StockPrice
                ).filter_by(
                    company_id=existing_company.id,
                    report_date=report_date
                ).first()

                if existing_record is not None:

                    logger.warning(
                        f"Stock data already exists: {report_date}"
                    )
                    continue

                record_data = {

                    "company_id": existing_company.id,
                    "report_date": report_date,

                    "open": None if pd.isna(row["Open"]) else row["Open"],
                    "high": None if pd.isna(row["High"]) else row["High"],
                    "low": None if pd.isna(row["Low"]) else row["Low"],
                    "close": None if pd.isna(row["Close"]) else row["Close"],
                    "volume": None if pd.isna(row["Volume"]) else int(row["Volume"])
                }

                stock_record = StockPrice(**record_data)

                records.append(stock_record)

            if not records:

                logger.info("No new stock records to insert")
                return True

            self.session.add_all(records)
            self.session.commit()

            logger.info(
                f"{len(records)} stock records inserted successfully"
            )

            return True

        except Exception:

            self.session.rollback()

            logger.exception("Stock data insertion failed")

            return False
