from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column


from src.database.connection import Base


class CompanyInfo(Base):

    __tablename__ = "company_info"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    symbol: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        unique=True
    )

    longName: Mapped[str | None] = mapped_column(
        String(250),
        nullable=True
    )

    sector: Mapped[str | None] = mapped_column(
        String(200),
        nullable=True
    )

    industry: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True
    )