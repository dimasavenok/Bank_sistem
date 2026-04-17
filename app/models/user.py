from sqlalchemy import String
from app.db.base import BaseModel
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.account import Account

class User(BaseModel):
    __tablename__ = 'users'
    username: Mapped[str] = mapped_column(String(15), nullable=False)
    email: Mapped[str] = mapped_column(String(30), unique=True)
    password: Mapped[str] = mapped_column(String(255))
    is_active: Mapped[bool] = mapped_column(default=True)

    account: Mapped[list["Account"]] = relationship(back_populates="owner", lazy="selectin")