from datetime import datetime

from sqlalchemy import CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column

from backend.models.BaseEntity import BaseEntity


class Transaction(BaseEntity):
    __tablename__ = "transactions"

    __table_args__ = (
        CheckConstraint("amount > 0", name="check_amount"),
    )

    id_transaction: Mapped[str] = mapped_column(
        primary_key=True
    )

    amount: Mapped[float] = mapped_column(
        nullable=False
    )

    date: Mapped[datetime] = mapped_column(
        nullable=False
    )