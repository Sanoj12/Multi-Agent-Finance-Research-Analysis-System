
from datetime import date
from decimal import Decimal
from sqlalchemy.orm import Mapped, mapped_column
from src.database.connection import Base

from sqlalchemy import(
    Integer,Date,Numeric,ForeignKey,UniqueConstraint
)


class BalanceSheet(Base):

    __tablename__ = "balance_sheets"

    __table_args__ = (
        UniqueConstraint(
            "company_id",
            "report_date",
            name="unique_company_balance_report_date"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,primary_key=True,
        autoincrement=True
    )

    company_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("company_info.id"),
        nullable=False
    )


    report_date: Mapped[date] = mapped_column(
        Date,nullable=False
    )

    total_assets: Mapped[Decimal | None] = mapped_column(
        Numeric(20,2),
        nullable=True
    )
    
    total_liabilities: Mapped[Decimal | None] = mapped_column(
        Numeric(20,2),nullable=True
    ) 

    cash: Mapped[Decimal | None] = mapped_column(
        Numeric(20,2),nullable=True
    )

    total_debt: Mapped[Decimal | None] = mapped_column(
        Numeric(20,2),nullable = True
    )
    stockholders_equity: Mapped[Decimal | None] = mapped_column(
        Numeric(20, 2),
        nullable=True
    )




