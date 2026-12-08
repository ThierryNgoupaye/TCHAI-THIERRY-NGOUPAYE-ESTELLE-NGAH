from typing import Optional

from sqlalchemy import select, or_
from sqlalchemy.orm import Session, scoped_session

from backend.models.LigneTransaction import LigneTransaction
from backend.models.Transaction import Transaction
from backend.repositories.BaseRepository import BaseRepository


class LigneTransactionRepository(BaseRepository[LigneTransaction, str]):

    def __init__(self, session: scoped_session[Session]):
        super().__init__(LigneTransaction, session)

    def find_by_sender_and_receiver(self, sender_id: Optional[int] = None, receiver_id: Optional[int] = None) -> list[LigneTransaction]:

        if sender_id is None and receiver_id is None:
            raise ValueError("Au moins un identifiant doit être renseigné.")
        stmt = select(LigneTransaction).join(LigneTransaction.transaction)
        if sender_id is not None:
            stmt = stmt.where(LigneTransaction.id_sender == sender_id)
        if receiver_id is not None:
            stmt = stmt.where(LigneTransaction.id_receiver == receiver_id)
        stmt = stmt.order_by(Transaction.date.desc())
        return list(self._session.scalars(stmt).all())

    def find_by_user(self, user_id: int) -> list[LigneTransaction]:
        stmt = (
            select(LigneTransaction)
            .join(LigneTransaction.transaction)
            .where(
                or_(LigneTransaction.id_sender == user_id,LigneTransaction.id_receiver == user_id)
            )
            .order_by(Transaction.date.desc())
        )
        return list(self._session.scalars(stmt).all())