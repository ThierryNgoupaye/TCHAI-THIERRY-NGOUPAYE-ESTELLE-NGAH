from sqlalchemy import ForeignKey, CheckConstraint, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.models.BaseModel import BaseModel


class LigneTransaction(BaseModel):

    __tablename__ = "ligne_transaction"

    __table_args__ = (
        CheckConstraint(
            "id_sender != id_receiver",
            name="check_different_users"
        ),
        Index("idx_sender", "id_sender"),
        Index("idx_receiver", "id_receiver"),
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
    sender: Mapped["User"] = relationship(
        foreign_keys=[id_sender],
    )
    receiver: Mapped["User"] = relationship(
        foreign_keys=[id_receiver],
    )
    transaction: Mapped["Transaction"] = relationship(
        foreign_keys=[id_transaction],
    )