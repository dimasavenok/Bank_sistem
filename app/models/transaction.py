from sqlalchemy import String, Numeric, Text, Integer, ForeignKey, CheckConstraint
from app.db.base import BaseModel
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.account import Account

class Transaction(BaseModel):
    __tablename__ = 'transactions'
    __table_args__= (
        CheckConstraint("amount>0", name="check_transaction_amount_positive"),
        CheckConstraint("source_account!=target_account", name="check_transaction_accounts_not_equal")
    )
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.id'))
    from_account_id: Mapped[int] = mapped_column(ForeignKey("accounts.id", ondelete="RESTRICT"), nullable=False)
    to_account_id: Mapped[int] = mapped_column(ForeignKey("accounts.id", ondelete="RESTRICT"), nullable=False)
    amount: Mapped[Numeric] = mapped_column(Numeric, nullable=False)
    previous_hash: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    current_hash: Mapped[str] = mapped_column(String(64), nullable=False, unique=True, index=True)

    source_account: Mapped["Account"] = relationship(back_populates="Account", lazy="selectin")
    target_account: Mapped["Account"] = relationship(back_populates="Account", lazy="selectin")


