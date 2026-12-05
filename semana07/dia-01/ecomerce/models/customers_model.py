from sqlalchemy import Integer, String, relantionship
from sqlalchemy.orm import Mapped, mapped_column
from db import db

class Customermodel(db.Model):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    last_name: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    document_number: Mapped[str] = mapped_column(String(8), nullable=False, unique=True)
    address: Mapped[str] = mapped_column(String, nullable=False)

    # Relacion
    sales = relantionship("saleModel" , back_populates="customers")
    