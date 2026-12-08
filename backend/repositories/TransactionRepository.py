from datetime import date, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session, scoped_session

from backend.models.Transaction import Transaction
from backend.repositories.BaseRepository import BaseRepository


class TransactionRepository(BaseRepository[Transaction, str]):

    def __init__(self, session: scoped_session[Session]):
        super().__init__(Transaction, session)

    def find_by_date(self, day: date) -> list[Transaction]:
        return self.find_by_date_range(day, day)

    def find_by_date_range(self, start_date: date, end_date: date) -> list[Transaction]:
        end_exclusive = end_date + timedelta(days=1)
        stmt = (
            select(Transaction)
                .where(Transaction.date >= start_date, Transaction.date < end_exclusive)
                .order_by(Transaction.date.desc())
        )
        return list(self._session.scalars(stmt).all())