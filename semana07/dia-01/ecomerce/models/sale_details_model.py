from sqlalchemy import Integer, DECIMAL, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db import db

class Customermodel(db.Model):
    __tablename__ = "sale_details"

    id: Mapped[str] = mapped_column(Integer, primary_key=True)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    price: Mapped[float] = mapped_column(DECIMAL(10,4), nullable=False)
    total: Mapped[float] = mapped_column(DECIMAL(10,4), nullable=False)

    # Llaves foraneos
    product_id:Mapped[int] = mapped_column(ForeignKey('products.id'), nullable=False) 
    sale_id:Mapped[int] = mapped_column(ForeignKey('sales.id'), nullable=False)

    # Relacion
    sales = relationship("SaleModel", back_populates="sales_details")
    