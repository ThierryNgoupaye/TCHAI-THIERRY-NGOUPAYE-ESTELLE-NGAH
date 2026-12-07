from datetime import datetime
from decimal import Decimal

from sqlalchemy import CheckConstraint, Numeric, String, func, Index
from sqlalchemy.orm import Mapped, mapped_column

from backend.models.BaseEntity import BaseEntity


class Transaction(BaseEntity):
    __tablename__ = "transactions"

    __table_args__ = (
        CheckConstraint("amount > 0", name="check_amount"),
        Index("idx_transaction_date", "date"),
    )

    id_transaction: Mapped[str] = mapped_column(
        String(50),
        primary_key=True
    )

    amount: Mapped[Decimal] = mapped_column(
        Numeric(15,2),
        default=Decimal("0.00"),
        nullable=False
    )

    date: Mapped[datetime] = mapped_column(
        server_default= func.current_timestamp(),
        nullable=False
    )