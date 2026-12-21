
from datetime import date
from decimal import Decimal
from sqlalchemy.orm import Mapped, mapped_column
from src.database.connection import Base

from sqlalchemy import(
    Integer,Date,Numeric,ForeignKey,UniqueConstraint
)



class IncomeStatement(Base):

    __tablename__ = "income_statements"


    __table_args__ = (
       UniqueConstraint(  
          "company_id",
          "report_date",
          name="unique_company_income_report_date"
       ),
    )

    ##primary key

    id: Mapped[int] = mapped_column(
         Integer,primary_key=True,autoincrement=True
    )

    ##foreign key

    company_id:Mapped[int] = mapped_column(
        Integer,
        ForeignKey("company_info.id")

    )


    report_date:Mapped[date] = mapped_column(
        Date,nullable=False
    )


    operating_revenue: Mapped[Decimal | None] = mapped_column(
        Numeric(20,2),nullable=True
    )

    gross_profit : Mapped[Decimal | None] = mapped_column(
        Numeric(20,2),nullable=True
    )

    operating_income: Mapped[Decimal | None] = mapped_column(
        Numeric(20,2),
        nullable=True
    )

    net_income : Mapped[Decimal | None ] = mapped_column(Numeric(20,2),nullable=True)


    cost_of_revenue: Mapped[Decimal | None] = mapped_column(Numeric(20,2),nullable=True)



