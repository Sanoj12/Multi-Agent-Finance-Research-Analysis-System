
from datetime import date
from decimal import Decimal

from sqlalchemy import (
    Integer,
    Date,
    Numeric,
    BigInteger,
    ForeignKey,
    UniqueConstraint
)

from sqlalchemy.orm import Mapped, mapped_column


from src.database.connection import Base


class StockPrice(Base):

    __tablename__ = "stock_prices"

    __table_args__ = (
        UniqueConstraint(
            "company_id",
            "report_date",
            name="unique_company_stock_date"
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
        "report_date",
        Date,
        nullable=False
    )

    open: Mapped[Decimal | None] = mapped_column(
        Numeric(20, 4),
        nullable=True
    )

    high: Mapped[Decimal | None] = mapped_column(
        Numeric(20, 4),
        nullable=True
    )

    low: Mapped[Decimal | None] = mapped_column(
        Numeric(20, 4),
        nullable=True
    )

    close: Mapped[Decimal | None] = mapped_column(
        Numeric(20, 4),
        nullable=True
    )

    volume: Mapped[int | None] = mapped_column(
        BigInteger,
        nullable=True
    )
