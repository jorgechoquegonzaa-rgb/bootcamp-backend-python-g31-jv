from sqlalchemy import Integer, String, Float, Text, DECIMAL, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from db import db

class Customermodel(db.Model):
    __tablename__ = "categories"
    id: Mapped[str] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Relacion
    products = relationship("ProductModel",
    back_populates="")

    
    