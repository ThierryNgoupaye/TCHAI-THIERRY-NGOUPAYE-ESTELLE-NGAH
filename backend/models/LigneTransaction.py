from sqlalchemy import ForeignKey, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column

from backend.models.BaseEntity import BaseEntity


class LigneTransaction(BaseEntity):

    __tablename__ = "ligne_transaction"

    __table_args__ = (
        CheckConstraint(
            "id_sender != id_receiver",
            name="check_different_users"
        ),
    )

    id_transaction: Mapped[str] = mapped_column(
        ForeignKey("transactions.id_transaction"),
        primary_key=True
    )

    id_sender: Mapped[int] = mapped_column(
        ForeignKey("users.id_user"),
        nullable=False
    )

    id_receiver: Mapped[int] = mapped_column(
        ForeignKey("users.id_user"),
        nullable=False
    )