
from datetime import date
from decimal import Decimal

from sqlalchemy import (
    Integer,
    Date,
    Numeric,
    ForeignKey,
    UniqueConstraint
)

from sqlalchemy.orm import Mapped, mapped_column

from src.database.connection import Base


class CashFlow(Base):

    __tablename__ = "cash_flows"

    __table_args__ = (
        UniqueConstraint(
            "company_id",
            "report_date",
            name="uq_company_cash_flow_report_date"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    company_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("company_info.id"),
        nullable=False
    )

    report_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    operating_cash_flow: Mapped[Decimal | None] = mapped_column(
        Numeric(20, 2),
        nullable=True
    )

    investing_cash_flow: Mapped[Decimal | None] = mapped_column(
        Numeric(20, 2),
        nullable=True
    )

    financing_cash_flow: Mapped[Decimal | None] = mapped_column(
        Numeric(20, 2),
        nullable=True
    )

    capital_expenditure: Mapped[Decimal | None] = mapped_column(
        Numeric(20, 2),
        nullable=True
    )
