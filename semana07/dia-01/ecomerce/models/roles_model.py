from db import db
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String

class RoleModel(db.Model):
    __tablename__ = "roles"

    # Nullable = Flase => no se permiten nulos
    id:Mapped[int]  = mapped_column(Integer, primary_key=True)
    name:Mapped[str] = mapped_column(String(100), nullable=False)

    users = relationship("usersModel", back_populates="role")


