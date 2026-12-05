from sqlalchemy import Integer, String, DECIMAL, Enum as SQLEnum, DateTime, func, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from db import db

# Para crear un Enum
# Debes de hacer la siguiente importacion
from enum import Enum
class SaleStatus(str, Enum):
    PENDING = "PENDING"
    CONFIMED = "CONFIMED"
    CANDELED = "CANCELED"


class Customermodel(db.Model):
    __tablename__ = "sales"

    ip: Mapped[int] = mapped_column(Integer, primary_key=True)
    code: Mapped[str] = mapped_column(String(7), nullable=False)
    total: Mapped[float] = mapped_column(DECIMAL(10,4), nullable=False)
    status: Mapped[str] = mapped_column(SQLEnum(SaleStatus), default=SaleStatus.PENDING)
    created_at: Mapped[DateTime] = mapped_column(DateTime, default=func.now())

    # LLave foranea
    customer_id:Mapped[int] = mapped_column(ForeignKey("customers.id"), nullable=False)

    # Relacion
    customer=relationship("CustomerModel", back_populates="sales")

    # relacion
    customer = relationship("CustomerModel", back_populates="sales")
    sale_details = relationship()