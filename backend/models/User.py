from decimal import Decimal

from sqlalchemy import String, CheckConstraint, Numeric, text
from sqlalchemy.orm import Mapped, mapped_column
from backend.models.BaseEntity import BaseEntity


class User(BaseEntity):
    __tablename__ = "users"

    __table_args__ = (
        CheckConstraint("balance >= 0", name="check_balance"),
    )

    id_user: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    surname: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
        unique=True
    )

    balance: Mapped[Decimal] = mapped_column(
        Numeric(15,2),
        server_default=text("0.00"),
        nullable=False
    )

    password: Mapped[str] = mapped_column(
        "password_hash",
        String(255),
        nullable=False
    )