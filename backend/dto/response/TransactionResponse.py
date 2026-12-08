from __future__ import annotations

from datetime import datetime, timezone
from decimal import Decimal
from typing import Self

from pydantic import Field

from backend.dto.BaseDTO import BaseDTO
from backend.dto.response.UserSummaryResponse import UserSummaryResponse
from backend.models.BaseModel import BaseModel
from backend.models.LigneTransaction import LigneTransaction


class TransactionResponse(BaseDTO):

    id_transaction: str = Field(min_length=1, max_length=50)
    amount: Decimal     = Field(
        gt=0,
        max_digits=15,
        decimal_places=2,
        allow_inf_nan=False
    )
    date: datetime
    sender: UserSummaryResponse
    receiver: UserSummaryResponse

    @classmethod
    def from_model(cls, model: BaseModel) -> Self:
        if not isinstance(model, LigneTransaction):
            raise TypeError("Une LigneTransaction est attendue.")

        transaction = model.transaction
        date = transaction.date.astimezone(timezone.utc)


        return cls(
            id_transaction=transaction.id_transaction,
            amount=transaction.amount,
            date=date,
            sender=UserSummaryResponse.from_model(model.sender),
            receiver=UserSummaryResponse.from_model(model.receiver)
        )
