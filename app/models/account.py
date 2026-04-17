from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import BaseModel
from app.models.user import User
from app.models.transaction import Transaction


class Account(BaseModel):
    __tablename__ = 'accounts'
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    is_active: Mapped[bool] = mapped_column(default=True)
    currency: Mapped[str] = mapped_column(String(3), default="RUB")

    owner: Mapped["User"] = relationship(back_populates="accounts")
    outgoing_transactions: Mapped[list["Transaction"]] = relationship(foreign_keys="[Transaction.from_account_id]", back_populates="source_account")
    incoming_transactions: Mapped[list["Transaction"]] = relationship(foreign_keys="[Transaction.to_account_id]", back_populates="target_account")